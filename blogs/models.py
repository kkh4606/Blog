from django.db import models


# Create your models here.


class Blog(models.Model):
    """My blog model."""

    content = models.CharField()
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.content
