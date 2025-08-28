from rest_framework import viewsets, filters
from .models import Contact, BlogPost, PortfolioItem
from .serializers import ContactSerializer, BlogPostSerializer, PortfolioSerializer
from rest_framework.decorators import action
from rest_framework.response import Response

class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all().order_by('-created_at')
    serializer_class = ContactSerializer

class BlogPostViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.filter(published=True).order_by('-created_at')
    serializer_class = BlogPostSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'excerpt', 'content']

class PortfolioViewSet(viewsets.ModelViewSet):
    queryset = PortfolioItem.objects.all().order_by('-created_at')
    serializer_class = PortfolioSerializer
