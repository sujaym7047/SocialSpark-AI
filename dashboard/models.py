from django.db import models

# Create your models here.
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    caption = models.TextField()
    image = models.ImageField(upload_to='posts/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
class Post(models.Model):
    title = models.CharField(max_length=200)
    caption = models.TextField()
    image = models.ImageField(upload_to='posts/')
    platform = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)