# video_auth/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),

    # User authentication (your custom accounts app)
    path('accounts/', include('accounts.urls')),

    # Built-in Django authentication URLs
    path('', include('django.contrib.auth.urls')),

    # Video app URLs (home, upload, detail, etc.)
    path('', include('videos.urls')),
]

# Serve media files (video uploads) in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
