from django.urls import path, include
from rest_framework import routers
from .views import ContactViewSet, BlogPostViewSet, PortfolioViewSet

router = routers.DefaultRouter()
router.register(r'contacts', ContactViewSet, basename='contact')
router.register(r'posts', BlogPostViewSet, basename='post')
router.register(r'portfolio', PortfolioViewSet, basename='portfolio')

urlpatterns = [
    path('', include(router.urls)),
]
