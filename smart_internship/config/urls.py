"""
URL configuration for smart_internship project.
Includes both API endpoints and template-rendering views.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),
    
    # ==================== Template Views (HTML Pages) ====================
    # Core app handles rendering all frontend templates
    path('', include('core.urls')),
    
    # ==================== API Endpoints ====================
    path('api/accounts/', include('apps.accounts.urls')),
    path('api/institutions/', include('apps.institutions.urls')),
    path('api/coordinators/', include('apps.coordinators.urls')),
    path('api/students/', include('apps.students.urls')),
    path('api/internships/', include('apps.internships.urls')),
    path('api/trainers/', include('apps.trainers.urls')),
    path('api/reports/', include('apps.reports.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
