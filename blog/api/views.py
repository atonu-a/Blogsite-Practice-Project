from rest_framework import status, generics, viewsets
from .serializers import PostSerializer
from blog.models import Post

class PostListCreateView(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer