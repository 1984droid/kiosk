"""
API Version Information Endpoints
Separated from versioning.py to avoid circular imports
"""

from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.utils import timezone


# API Version Information
API_VERSIONS = {
    '1.0': {
        'status': 'current',
        'released': '2026-03-18',
        'deprecated': None,
        'sunset': None,
        'changes': [
            'Initial release with all core endpoints',
            'API Key authentication',
            'Comprehensive caching layer',
            'Monitoring and logging',
            'Webhook system',
            'Advanced analytics and reporting',
            'Background job integration',
        ],
        'endpoints': {
            'branches': '/api/v1/branches/',
            'employees': '/api/v1/employees/',
            'employee-punches': '/api/v1/employee-punches/',
            'customers': '/api/v1/customers/',
            'service-orders': '/api/v1/service-orders/',
            'parts-orders': '/api/v1/parts-orders/',
            'parts-transfers': '/api/v1/parts-transfers/',
            'webhooks': '/api/v1/webhooks/',
            'reporting': '/api/v1/reporting/',
            'tasks': '/api/v1/tasks/',
        }
    },
    '2.0': {
        'status': 'planned',
        'released': None,
        'deprecated': None,
        'sunset': None,
        'changes': [
            'GraphQL endpoint',
            'WebSocket support for real-time updates',
            'Enhanced filtering with complex queries',
            'Batch operations support',
        ],
        'endpoints': {}
    }
}


def get_version_info(version):
    """Get information about a specific API version"""
    return API_VERSIONS.get(version, None)


def _get_deprecation_message(info):
    """Generate deprecation message based on version status"""
    status = info['status']

    if status == 'current':
        return None
    elif status == 'deprecated':
        sunset = info.get('sunset', 'TBD')
        return f"This API version is deprecated and will be sunset on {sunset}. Please migrate to the latest version."
    elif status == 'sunset':
        return "This API version has been sunset and is no longer available."
    elif status == 'planned':
        return "This API version is planned but not yet available."

    return None


# ============================================================================
# VERSION INFORMATION ENDPOINTS
# ============================================================================

@api_view(['GET'])
def api_versions(request):
    """
    List all available API versions and their status

    GET /api/versions/
    """
    versions_list = []

    for version, info in sorted(API_VERSIONS.items(), reverse=True):
        version_data = {
            'version': version,
            'status': info['status'],
            'released': info['released'],
            'endpoints_url': f'/api/v{version.split(".")[0]}/',
        }

        # Add deprecation info if applicable
        if info.get('deprecated'):
            version_data['deprecated'] = info['deprecated']
            version_data['sunset'] = info.get('sunset')

        versions_list.append(version_data)

    return Response({
        'current_version': '1.0',
        'default_version': '1.0',
        'versions': versions_list,
        'versioning_schemes': [
            'URL path: /api/v1/resource/',
            'Accept header: Accept: application/json; version=1.0',
            'Query parameter: ?version=1.0'
        ]
    })


@api_view(['GET'])
def api_version_detail(request, version):
    """
    Get detailed information about a specific API version

    GET /api/versions/{version}/
    """
    info = get_version_info(version)

    if not info:
        return Response({
            'error': 'Version not found',
            'available_versions': list(API_VERSIONS.keys())
        }, status=404)

    response_data = {
        'version': version,
        'status': info['status'],
        'released': info['released'],
        'changes': info['changes'],
        'endpoints': info['endpoints'],
    }

    # Add deprecation info
    if info.get('deprecated'):
        response_data['deprecation'] = {
            'deprecated_date': info['deprecated'],
            'sunset_date': info.get('sunset'),
            'message': _get_deprecation_message(info)
        }

    return Response(response_data)


@api_view(['GET'])
def api_changelog(request):
    """
    Get complete API changelog across all versions

    GET /api/changelog/
    """
    changelog = []

    for version in sorted(API_VERSIONS.keys(), reverse=True):
        info = API_VERSIONS[version]

        if info['released']:
            changelog.append({
                'version': version,
                'date': info['released'],
                'status': info['status'],
                'changes': info['changes']
            })

    return Response({
        'changelog': changelog,
        'last_updated': timezone.now().isoformat()
    })
