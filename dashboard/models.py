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

from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    caption = models.TextField()

    image_url = models.URLField(blank=True)

    platform = models.CharField(
        max_length=50,
        choices=[
            ('facebook', 'Facebook'),
            ('instagram', 'Instagram')
        ]
    )

    status = models.CharField(
        max_length=20,
        default='pending'
    )

    scheduled_time = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Analytics(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    likes = models.IntegerField(default=0)
    comments = models.IntegerField(default=0)
    reach = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)