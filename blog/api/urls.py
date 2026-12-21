from django.urls import path, include
from . import views

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('posts', views.PostListCreateView, basename = "post_list")
router.register('comments', views.CommentListCreateView, basename = "comment_list")



urlpatterns = [
    path('', include(router.urls)),

]
