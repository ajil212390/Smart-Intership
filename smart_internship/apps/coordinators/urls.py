from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CoordinatorViewSet

router = DefaultRouter()
router.register(r'', CoordinatorViewSet, basename='coordinator')

urlpatterns = [
    path('', include(router.urls)),
]
