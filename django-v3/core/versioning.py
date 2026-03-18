"""
API Versioning Strategy
Supports URL-based, header-based, and parameter-based versioning
"""

from rest_framework import versioning


class CustomVersioning(versioning.URLPathVersioning):
    """
    Custom versioning scheme with enhanced features

    Supports:
    - URL path versioning: /api/v1/resource/
    - Header versioning: Accept: application/json; version=1.0
    - Query parameter: ?version=1.0

    Version format: major.minor (e.g., 1.0, 2.0)
    """

    default_version = '1.0'
    allowed_versions = ['1.0', '2.0']
    version_param = 'version'

    def determine_version(self, request, *args, **kwargs):
        """
        Determine API version from URL, header, or query parameter
        Priority: URL > Header > Query Parameter > Default
        """
        # Try URL path first
        version = super().determine_version(request, *args, **kwargs)

        # Try Accept header
        if not version:
            accept_header = request.META.get('HTTP_ACCEPT', '')
            if 'version=' in accept_header:
                version_parts = accept_header.split('version=')
                if len(version_parts) > 1:
                    version = version_parts[1].split(';')[0].strip()

        # Try query parameter
        if not version:
            version = request.query_params.get(self.version_param)

        # Use default if none found
        if not version:
            version = self.default_version

        # Validate version
        if version not in self.allowed_versions:
            self.invalid_version(version, request, *args, **kwargs)

        return version


def get_deprecation_info(version):
    """Get deprecation timeline for a version"""
    # Import here to avoid circular import
    from .version_views import get_version_info, _get_deprecation_message

    info = get_version_info(version)
    if not info:
        return None

    return {
        'version': version,
        'status': info['status'],
        'deprecated_date': info.get('deprecated'),
        'sunset_date': info.get('sunset'),
        'message': _get_deprecation_message(info)
    }


class DeprecationWarningMiddleware:
    """
    Middleware to add deprecation warnings to responses
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Add version info to response headers
        if hasattr(request, 'version'):
            response['API-Version'] = request.version

            # Add deprecation warning if applicable
            deprecation_info = get_deprecation_info(request.version)
            if deprecation_info and deprecation_info['message']:
                response['Deprecation'] = 'true'
                response['Sunset'] = deprecation_info.get('sunset_date', '')
                response['Link'] = '</api/versions/>; rel="latest-version"'

        return response
