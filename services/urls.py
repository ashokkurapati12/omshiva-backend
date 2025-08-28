from django.urls import path, include
from rest_framework import routers
from .views import ServiceViewSet

router = routers.DefaultRouter()
router.register(r'services', ServiceViewSet, basename='service')

urlpatterns = [
    path('', include(router.urls)),
]
