from django.db import models
from shared.models import TimeStampMixin
from django.contrib.auth.models import User
from autoslug import AutoSlugField


class Post(TimeStampMixin):
    title = models.CharField(max_length=255)
    desc = models.TextField()
    slug = AutoSlugField(populate_from = 'title', unique=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    
    def __str__(self) -> str:
        return f"{self.title}"


class Comment(TimeStampMixin):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    commenter = models.ForeignKey(User, on_delete=models.CASCADE, related_name="commented")
    comment_msg = models.TextField()
    
    def __str__(self) -> str:
        return f"{self.commenter.username} -> {self.comment_msg}"
