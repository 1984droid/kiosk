"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from core.monitoring import health_check, health_detailed, metrics_dashboard
from core.version_views import api_versions, api_version_detail, api_changelog

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('core.urls')),

    # API Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # API Versioning
    path('api/versions/', api_versions, name='api-versions'),
    path('api/versions/<str:version>/', api_version_detail, name='api-version-detail'),
    path('api/changelog/', api_changelog, name='api-changelog'),

    # Health & Monitoring
    path('health/', health_check, name='health-check'),
    path('health/detailed/', health_detailed, name='health-detailed'),
    path('api/v1/metrics/', metrics_dashboard, name='metrics-dashboard'),
]
