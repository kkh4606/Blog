from django.db import models
from django.contrib.auth.models import User


# Create your models here.


class Blog(models.Model):
    """My blog model."""

    title = models.CharField(max_length=100)
    content = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    public = models.BooleanField(default=True)

    def __str__(self):
        return self.content


class PostComment(models.Model):
    """Post comment"""

    content = models.CharField(max_length=100)
    post = models.ForeignKey(Blog, on_delete=models.CASCADE)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.content
