# Excede Dashboard - Startup Guide

## Port Configuration
- **Backend API:** Port 8888 (accessible at http://192.168.12.196:8888)
- **Frontend Dashboard:** Port 8889 (accessible at http://localhost:8889 or http://192.168.12.196:8889)

## Startup Commands

### 1. Start Backend API (Port 8888)
```bash
cd C:\NextGenProjects\ExcedeBackend\django-v3
python manage.py runserver 0.0.0.0:8888
```

### 2. Start Frontend Dashboard (Port 8889)
```bash
cd C:\NextGenProjects\ExcedeBackend\excede-dashboard
npm run dev
```

## Configuration Files

### Backend (`django-v3/config/settings.py`)
```python
ALLOWED_HOSTS = ['*']  # Allows network access
```

### Frontend (`.env`)
```
VITE_API_BASE_URL=http://192.168.12.196:8888
VITE_API_KEY=excede_RHASwluoLKhunCp-N2Vrk6mIoz476mJN7Bj2zVijBC6r1lzrLhRk0Q
```

### Frontend (`vite.config.ts`)
```typescript
server: {
  port: 8889,
  proxy: {
    '/api': {
      target: 'http://192.168.12.196:8888',
      changeOrigin: true,
    },
  },
}
```

## Access URLs

- **Dashboard:** http://localhost:8889/
- **Dashboard (Network):** http://192.168.12.196:8889/
- **API:** http://192.168.12.196:8888/api/v1/
- **API Admin:** http://192.168.12.196:8888/admin/

## Troubleshooting

### Frontend connects to wrong port
1. Clear browser cache (Ctrl+Shift+R)
2. Open in incognito/private window
3. Check browser developer console (F12) -> Network tab to see actual requests

### Port already in use
Check what's using the port:
```bash
netstat -ano | findstr ":8888"
netstat -ano | findstr ":8889"
```

### API 404 errors
Make sure backend is running and reporting endpoints are registered in `core/urls.py`

### Invalid API key
Use the API key from `.env` file or create a new one:
```bash
python manage.py shell -c "from core.models import APIKey; key = APIKey.objects.create(name='Dashboard', created_by='admin', is_active=True, rate_limit_per_hour=10000); print(f'API Key: {key.key}')"
```
