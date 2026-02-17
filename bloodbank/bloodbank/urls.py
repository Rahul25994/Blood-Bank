from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('donors.urls')),
    path('accounts/', include('accounts.urls')),
    path('requests/', include('blood_requests.urls')),
    path('api/', include('api.urls')),
    path('donors/', include('donors.urls')),
    path('requests/', include('blood_requests.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
