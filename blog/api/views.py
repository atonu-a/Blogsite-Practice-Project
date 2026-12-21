from rest_framework import status, generics, viewsets
from .serializers import PostSerializer, CommentSerializer
from blog.models import Post, Comment
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django.db.models import Prefetch

class PostListCreateView(viewsets.ModelViewSet):
    queryset = Post.objects.select_related(
            "author"
        ).prefetch_related(
        Prefetch(
            "comments",
            queryset=Comment.objects.select_related(
                "commenter"
            )
        )
    )
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    lookup_field = 'slug'
    
class CommentListCreateView(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    # permission_classes = [IsAuthenticatedOrReadOnly]
    
    