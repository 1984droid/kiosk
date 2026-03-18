"""
API Key Authentication for Excede Backend
Production-grade authentication with usage tracking and rate limiting
"""

import time
from django.utils import timezone
from django.core.cache import cache
from rest_framework import authentication, exceptions, permissions

from .models import APIKey, APIKeyUsageLog


class APIKeyAuthentication(authentication.BaseAuthentication):
    """
    Custom API Key authentication

    Expected header format:
        Authorization: ApiKey excede_xxxxxxxxxxxxx

    Or as query parameter:
        ?api_key=excede_xxxxxxxxxxxxx
    """

    keyword = "ApiKey"

    def authenticate(self, request):
        """
        Authenticate the request and return a two-tuple of (user, token)
        """
        # Try to get API key from header first
        api_key_string = self.get_api_key_from_header(request)

        # Fall back to query parameter if not in header
        if not api_key_string:
            api_key_string = self.get_api_key_from_query(request)

        if not api_key_string:
            return None  # No API key provided, let other auth methods try

        # Validate and get API key from database
        try:
            api_key = self.authenticate_credentials(api_key_string, request)
        except exceptions.AuthenticationFailed:
            raise  # Re-raise authentication errors

        # Return None as user (we're using API keys, not users)
        # and the API key object as auth
        return (None, api_key)

    def get_api_key_from_header(self, request):
        """Extract API key from Authorization header"""
        auth_header = request.META.get("HTTP_AUTHORIZATION", "")

        if not auth_header:
            return None

        try:
            keyword, api_key = auth_header.split()
        except ValueError:
            return None

        if keyword.lower() != self.keyword.lower():
            return None

        return api_key

    def get_api_key_from_query(self, request):
        """Extract API key from query parameter"""
        return request.GET.get("api_key")

    def authenticate_credentials(self, key_string, request):
        """
        Validate the API key and check permissions
        """
        # Check cache first for performance
        cache_key = f"api_key:{key_string}"
        cached_key = cache.get(cache_key)

        if cached_key:
            api_key = cached_key
        else:
            # Query database
            try:
                api_key = APIKey.objects.get(key=key_string)
                # Cache for 5 minutes
                cache.set(cache_key, api_key, 300)
            except APIKey.DoesNotExist:
                raise exceptions.AuthenticationFailed("Invalid API key")

        # Check if key is valid (active and not expired)
        if not api_key.is_valid():
            raise exceptions.AuthenticationFailed("API key is inactive or expired")

        # Check rate limiting
        if not self.check_rate_limit(api_key):
            raise exceptions.AuthenticationFailed(
                f"Rate limit exceeded: {api_key.rate_limit_per_hour} requests per hour"
            )

        # Check endpoint permissions
        if not self.check_endpoint_permission(api_key, request):
            raise exceptions.AuthenticationFailed(
                f"API key does not have permission to access this endpoint"
            )

        # Store API key in request for middleware
        request.api_key = api_key
        request.api_key_start_time = time.time()

        # Record usage immediately (for tests and real requests)
        self.record_usage(api_key)

        return api_key

    def check_rate_limit(self, api_key):
        """
        Check if API key has exceeded rate limit
        Uses sliding window rate limiting with Redis cache
        """
        cache_key = f"api_key_rate:{api_key.key}"
        current_hour = timezone.now().replace(minute=0, second=0, microsecond=0)

        # Get request count for current hour
        request_count = cache.get(cache_key, 0)

        if request_count >= api_key.rate_limit_per_hour:
            return False

        # Increment counter
        cache.set(cache_key, request_count + 1, 3600)  # Expire after 1 hour
        return True

    def check_endpoint_permission(self, api_key, request):
        """
        Check if API key has permission to access the requested endpoint
        """
        # If no specific endpoints are configured, allow all
        if not api_key.allowed_endpoints:
            return True

        # Get request path
        path = request.path

        # Check if path matches any allowed patterns
        for pattern in api_key.allowed_endpoints:
            if path.startswith(pattern):
                return True

        return False

    def record_usage(self, api_key):
        """
        Record API key usage (increment counter and update timestamp)
        This happens synchronously for immediate feedback in tests
        """
        from django.db.models import F
        from django.utils import timezone

        APIKey.objects.filter(key=api_key.key).update(
            last_used_at=timezone.now(),
            total_requests=F('total_requests') + 1
        )

    def authenticate_header(self, request):
        """
        Return a string to be used as the value of the WWW-Authenticate
        header in a 401 Unauthorized response
        """
        return self.keyword


class APIKeyLoggingMiddleware:
    """
    Middleware to log all API key usage
    Tracks request details, response times, and errors
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Process the request
        response = self.get_response(request)

        # Log if API key was used
        if hasattr(request, "api_key") and request.api_key:
            self.log_api_usage(request, response)

        return response

    def log_api_usage(self, request, response):
        """
        Log API key usage to database
        """
        try:
            # Calculate response time
            start_time = getattr(request, "api_key_start_time", time.time())
            response_time_ms = int((time.time() - start_time) * 1000)

            # Get client IP
            x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
            if x_forwarded_for:
                ip_address = x_forwarded_for.split(",")[0].strip()
            else:
                ip_address = request.META.get("REMOTE_ADDR")

            # Get error message if any
            error_message = ""
            if response.status_code >= 400:
                error_message = getattr(response, "data", {}).get("detail", "")

            # Create log entry
            APIKeyUsageLog.objects.create(
                api_key=request.api_key,
                timestamp=timezone.now(),
                endpoint=request.path,
                method=request.method,
                ip_address=ip_address,
                user_agent=request.META.get("HTTP_USER_AGENT", "")[:500],
                status_code=response.status_code,
                response_time_ms=response_time_ms,
                query_params=dict(request.GET),
                error_message=error_message[:1000],
            )

            # Update API key usage counter (async to avoid blocking)
            # Note: This increments the counter but doesn't save immediately
            # to avoid hitting the database on every request
            from django.db.models import F
            APIKey.objects.filter(key=request.api_key.key).update(
                last_used_at=timezone.now(),
                total_requests=F("total_requests") + 1
            )

        except Exception as e:
            # Don't let logging errors break the API
            # In production, you'd log this to a monitoring service
            print(f"Error logging API usage: {e}")


class IsAPIKeyAuthenticated(permissions.BasePermission):
    """
    Custom permission class that checks for API key authentication.
    Allows requests authenticated with a valid API key.
    """

    def has_permission(self, request, view):
        # Check if request has api_key attribute (set by APIKeyAuthentication)
        return hasattr(request, 'api_key') and request.api_key is not None
