from rest_framework import viewsets 
from .models import BlogPost, Comment 
from .serializers import BlogPostSerializer, CommentSerializer
class BlogPostViewSet(viewsets.ModelViewSet): 
    queryset = BlogPost.objects.all() 
    serializer_class = BlogPostSerializer 
class CommentViewSet(viewsets.ModelViewSet): 
    queryset = Comment.objects.all() 
    serializer_class = CommentSerializer 

    # blog/views.py
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Blog API 🚀")
