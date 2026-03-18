"""
Production-Grade Webhook System
Notify external systems when data changes with retry logic and event tracking
"""

import hashlib
import hmac
import json
import logging
import requests
from datetime import datetime, timedelta
from django.db import models
from django.utils import timezone
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

logger = logging.getLogger('core.webhooks')


# ============================================================================
# WEBHOOK MODELS
# ============================================================================

class Webhook(models.Model):
    """
    Webhook subscription
    External systems register webhooks to receive notifications
    """

    # Webhook details
    url = models.URLField(max_length=500, help_text="Endpoint to POST events to")
    secret = models.CharField(max_length=100, help_text="Secret for HMAC signature verification")

    # Metadata
    name = models.CharField(max_length=100, help_text="Descriptive name")
    description = models.TextField(blank=True)
    api_key = models.ForeignKey('APIKey', on_delete=models.CASCADE, related_name='webhooks')

    # Event filtering
    events = models.JSONField(
        default=list,
        help_text="List of event types to subscribe to (e.g., ['service_order.created', 'employee_punch.updated'])"
    )
    filters = models.JSONField(
        default=dict,
        blank=True,
        help_text="Optional filters (e.g., {'brn_id': '120'})"
    )

    # Configuration
    is_active = models.BooleanField(default=True)
    retry_count = models.IntegerField(default=3, help_text="Number of retry attempts")
    timeout_seconds = models.IntegerField(default=30, help_text="Request timeout")

    # Statistics
    created_at = models.DateTimeField(auto_now_add=True)
    last_triggered_at = models.DateTimeField(null=True, blank=True)
    total_deliveries = models.IntegerField(default=0)
    failed_deliveries = models.IntegerField(default=0)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['api_key', 'is_active']),
            models.Index(fields=['is_active', 'created_at']),
        ]

    def __str__(self):
        return f"{self.name} -> {self.url}"

    def generate_signature(self, payload):
        """Generate HMAC-SHA256 signature for payload"""
        message = json.dumps(payload, sort_keys=True).encode('utf-8')
        signature = hmac.new(
            self.secret.encode('utf-8'),
            message,
            hashlib.sha256
        ).hexdigest()
        return f"sha256={signature}"

    def matches_event(self, event_type, event_data):
        """Check if this webhook should receive the event"""
        # Check if active
        if not self.is_active:
            return False

        # Check if event type matches
        if self.events and event_type not in self.events:
            return False

        # Check filters
        if self.filters:
            for key, value in self.filters.items():
                if event_data.get(key) != value:
                    return False

        return True


class WebhookDelivery(models.Model):
    """
    Webhook delivery attempt record
    Tracks all delivery attempts with full request/response data
    """

    # Relationships
    webhook = models.ForeignKey(Webhook, on_delete=models.CASCADE, related_name='deliveries')

    # Event details
    event_type = models.CharField(max_length=100, db_index=True)
    event_data = models.JSONField()

    # Delivery details
    request_url = models.URLField(max_length=500)
    request_headers = models.JSONField()
    request_body = models.JSONField()

    # Response details
    response_status = models.IntegerField(null=True, blank=True)
    response_headers = models.JSONField(null=True, blank=True)
    response_body = models.TextField(blank=True)

    # Status
    STATUS_PENDING = 'pending'
    STATUS_SUCCESS = 'success'
    STATUS_FAILED = 'failed'
    STATUS_RETRYING = 'retrying'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_SUCCESS, 'Success'),
        (STATUS_FAILED, 'Failed'),
        (STATUS_RETRYING, 'Retrying'),
    ]

    delivery_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
        db_index=True
    )

    # Retry tracking
    attempt_number = models.IntegerField(default=1)
    max_attempts = models.IntegerField(default=3)
    next_retry_at = models.DateTimeField(null=True, blank=True)

    # Timing
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    duration_ms = models.IntegerField(null=True, blank=True)

    # Error tracking
    error_message = models.TextField(blank=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['webhook', '-created_at']),
            models.Index(fields=['delivery_status', 'next_retry_at']),
            models.Index(fields=['event_type', '-created_at']),
        ]

    def __str__(self):
        return f"{self.event_type} -> {self.webhook.url} ({self.delivery_status})"


# ============================================================================
# WEBHOOK DELIVERY SYSTEM
# ============================================================================

class WebhookDeliveryService:
    """Service for delivering webhooks with retry logic"""

    @staticmethod
    def trigger_event(event_type, event_data, source_model=None):
        """
        Trigger webhook event for all matching subscriptions

        Args:
            event_type: Event type (e.g., 'service_order.created')
            event_data: Event payload data
            source_model: Optional source model instance
        """
        # Find matching webhooks
        webhooks = Webhook.objects.filter(is_active=True)

        triggered_count = 0
        for webhook in webhooks:
            if webhook.matches_event(event_type, event_data):
                WebhookDeliveryService.deliver_webhook(webhook, event_type, event_data)
                triggered_count += 1

        logger.info(f"Triggered {triggered_count} webhooks for event: {event_type}")
        return triggered_count

    @staticmethod
    def deliver_webhook(webhook, event_type, event_data):
        """
        Deliver webhook to endpoint
        Creates delivery record and attempts delivery
        """
        # Create payload
        payload = {
            'event_type': event_type,
            'event_data': event_data,
            'timestamp': timezone.now().isoformat(),
            'webhook_id': webhook.id,
        }

        # Generate signature
        signature = webhook.generate_signature(payload)

        # Prepare headers
        headers = {
            'Content-Type': 'application/json',
            'X-Webhook-Signature': signature,
            'X-Webhook-Event': event_type,
            'X-Webhook-Delivery-ID': '',  # Will be set after delivery record created
            'User-Agent': 'Excede-Webhook/1.0',
        }

        # Create delivery record
        delivery = WebhookDelivery.objects.create(
            webhook=webhook,
            event_type=event_type,
            event_data=event_data,
            request_url=webhook.url,
            request_headers=headers,
            request_body=payload,
            max_attempts=webhook.retry_count,
        )

        # Update delivery ID in headers
        headers['X-Webhook-Delivery-ID'] = str(delivery.id)
        delivery.request_headers = headers
        delivery.save(update_fields=['request_headers'])

        # Attempt delivery
        WebhookDeliveryService._attempt_delivery(delivery)

    @staticmethod
    def _attempt_delivery(delivery):
        """Attempt to deliver webhook"""
        import time

        start_time = time.time()

        try:
            # Make HTTP request
            response = requests.post(
                delivery.request_url,
                json=delivery.request_body,
                headers=delivery.request_headers,
                timeout=delivery.webhook.timeout_seconds,
            )

            # Calculate duration
            duration_ms = int((time.time() - start_time) * 1000)

            # Update delivery record
            delivery.response_status = response.status_code
            delivery.response_headers = dict(response.headers)
            delivery.response_body = response.text[:10000]  # Limit to 10KB
            delivery.duration_ms = duration_ms
            delivery.delivered_at = timezone.now()

            # Check if successful (2xx status)
            if 200 <= response.status_code < 300:
                delivery.delivery_status = WebhookDelivery.STATUS_SUCCESS
                delivery.webhook.total_deliveries += 1
                delivery.webhook.last_triggered_at = timezone.now()
                delivery.webhook.save(update_fields=['total_deliveries', 'last_triggered_at'])

                logger.info(f"Webhook delivered successfully: {delivery.id} in {duration_ms}ms")
            else:
                # Non-2xx response - schedule retry
                WebhookDeliveryService._schedule_retry(delivery, f"HTTP {response.status_code}")

        except requests.exceptions.Timeout:
            WebhookDeliveryService._schedule_retry(delivery, "Request timeout")

        except requests.exceptions.ConnectionError as e:
            WebhookDeliveryService._schedule_retry(delivery, f"Connection error: {str(e)}")

        except Exception as e:
            WebhookDeliveryService._schedule_retry(delivery, f"Unexpected error: {str(e)}")

        finally:
            delivery.save()

    @staticmethod
    def _schedule_retry(delivery, error_message):
        """Schedule retry for failed delivery"""
        delivery.error_message = error_message
        delivery.attempt_number += 1

        # Check if we should retry
        if delivery.attempt_number <= delivery.max_attempts:
            # Calculate exponential backoff: 2^attempt minutes
            backoff_minutes = 2 ** (delivery.attempt_number - 1)
            delivery.next_retry_at = timezone.now() + timedelta(minutes=backoff_minutes)
            delivery.delivery_status = WebhookDelivery.STATUS_RETRYING

            logger.warning(f"Webhook delivery failed (attempt {delivery.attempt_number}/{delivery.max_attempts}), "
                         f"retry in {backoff_minutes} minutes: {error_message}")
        else:
            # Max retries exceeded
            delivery.delivery_status = WebhookDelivery.STATUS_FAILED
            delivery.webhook.failed_deliveries += 1
            delivery.webhook.save(update_fields=['failed_deliveries'])

            logger.error(f"Webhook delivery failed permanently after {delivery.max_attempts} attempts: {error_message}")

    @staticmethod
    def retry_pending_deliveries():
        """
        Retry all pending webhook deliveries
        Should be called periodically (e.g., via cron job)
        """
        pending_deliveries = WebhookDelivery.objects.filter(
            delivery_status=WebhookDelivery.STATUS_RETRYING,
            next_retry_at__lte=timezone.now()
        )

        retry_count = 0
        for delivery in pending_deliveries:
            WebhookDeliveryService._attempt_delivery(delivery)
            retry_count += 1

        logger.info(f"Retried {retry_count} pending webhook deliveries")
        return retry_count


# ============================================================================
# SIGNAL HANDLERS FOR AUTOMATIC WEBHOOK TRIGGERS
# ============================================================================

def trigger_model_webhook(sender, instance, created, **kwargs):
    """Generic webhook trigger for model changes"""
    model_name = sender.__name__.lower()
    action = 'created' if created else 'updated'
    event_type = f"{model_name}.{action}"

    # Prepare event data (serialize model instance)
    from rest_framework import serializers

    # Get appropriate serializer
    serializer_map = {
        'branch': 'core.serializers.BranchSerializer',
        'employee': 'core.serializers.EmployeeSerializer',
        'serviceorder': 'core.serializers.ServiceOrderListSerializer',
        'customer': 'core.serializers.CustomerSerializer',
        'employeepunch': 'core.serializers.EmployeePunchSerializer',
    }

    if model_name in serializer_map:
        from django.utils.module_loading import import_string
        serializer_class = import_string(serializer_map[model_name])
        serializer = serializer_class(instance)
        event_data = serializer.data
    else:
        event_data = {'id': str(instance.pk)}

    # Trigger webhooks
    WebhookDeliveryService.trigger_event(event_type, event_data, instance)


# Register signal handlers for key models
@receiver(post_save, sender='core.ServiceOrder')
def service_order_webhook(sender, instance, created, **kwargs):
    trigger_model_webhook(sender, instance, created, **kwargs)


@receiver(post_save, sender='core.EmployeePunch')
def employee_punch_webhook(sender, instance, created, **kwargs):
    trigger_model_webhook(sender, instance, created, **kwargs)


@receiver(post_delete, sender='core.ServiceOrder')
def service_order_deleted_webhook(sender, instance, **kwargs):
    event_type = f"{sender.__name__.lower()}.deleted"
    event_data = {'id': str(instance.pk)}
    WebhookDeliveryService.trigger_event(event_type, event_data, instance)


# ============================================================================
# WEBHOOK API VIEWSETS
# ============================================================================

from rest_framework import serializers as drf_serializers


class WebhookSerializer(drf_serializers.ModelSerializer):
    class Meta:
        model = Webhook
        fields = ['id', 'url', 'name', 'description', 'events', 'filters',
                  'is_active', 'retry_count', 'timeout_seconds',
                  'created_at', 'last_triggered_at', 'total_deliveries', 'failed_deliveries']
        read_only_fields = ['id', 'created_at', 'last_triggered_at', 'total_deliveries', 'failed_deliveries']


class WebhookDeliverySerializer(drf_serializers.ModelSerializer):
    webhook_name = drf_serializers.CharField(source='webhook.name', read_only=True)

    class Meta:
        model = WebhookDelivery
        fields = ['id', 'webhook', 'webhook_name', 'event_type', 'delivery_status',
                  'attempt_number', 'max_attempts', 'created_at', 'delivered_at',
                  'duration_ms', 'response_status', 'error_message']


class WebhookViewSet(viewsets.ModelViewSet):
    """
    Webhook subscription management

    list: Get all webhooks
    create: Register new webhook
    retrieve: Get webhook details
    update: Update webhook
    destroy: Delete webhook
    test: Test webhook delivery
    """
    serializer_class = WebhookSerializer

    def get_queryset(self):
        # Filter to current API key's webhooks
        if hasattr(self.request, 'api_key'):
            return Webhook.objects.filter(api_key=self.request.api_key)
        return Webhook.objects.none()

    def perform_create(self, serializer):
        # Auto-generate secret if not provided
        import secrets
        if not serializer.validated_data.get('secret'):
            serializer.validated_data['secret'] = secrets.token_urlsafe(32)

        # Set API key from request
        serializer.save(api_key=self.request.api_key)

    @action(detail=True, methods=['post'])
    def test(self, request, pk=None):
        """Test webhook delivery with sample event"""
        webhook = self.get_object()

        # Create test event
        test_event = {
            'test': True,
            'message': 'This is a test webhook delivery',
            'timestamp': timezone.now().isoformat(),
        }

        # Deliver webhook
        WebhookDeliveryService.deliver_webhook(webhook, 'test.event', test_event)

        return Response({
            'message': 'Test webhook sent',
            'url': webhook.url
        })

    @action(detail=True, methods=['get'])
    def deliveries(self, request, pk=None):
        """Get delivery history for webhook"""
        webhook = self.get_object()
        deliveries = webhook.deliveries.all()[:100]  # Last 100 deliveries
        serializer = WebhookDeliverySerializer(deliveries, many=True)
        return Response(serializer.data)


class WebhookDeliveryViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Webhook delivery history

    list: Get all deliveries
    retrieve: Get delivery details
    retry: Retry failed delivery
    """
    serializer_class = WebhookDeliverySerializer

    def get_queryset(self):
        # Filter to current API key's webhook deliveries
        if hasattr(self.request, 'api_key'):
            return WebhookDelivery.objects.filter(webhook__api_key=self.request.api_key)
        return WebhookDelivery.objects.none()

    @action(detail=True, methods=['post'])
    def retry(self, request, pk=None):
        """Manually retry a failed delivery"""
        delivery = self.get_object()

        if delivery.delivery_status == WebhookDelivery.STATUS_SUCCESS:
            return Response(
                {'error': 'Cannot retry successful delivery'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Reset for retry
        delivery.attempt_number += 1
        delivery.delivery_status = WebhookDelivery.STATUS_RETRYING
        delivery.save()

        # Attempt delivery
        WebhookDeliveryService._attempt_delivery(delivery)

        return Response({
            'message': 'Delivery retry attempted',
            'status': delivery.delivery_status
        })
