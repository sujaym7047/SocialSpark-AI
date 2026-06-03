from django.shortcuts import render
from ai_engine.services import generate_image

# Create your views here.
from django.http import HttpResponse

def home(request):
    return render(request, "dashboard/home.html")
def generate_post(request):
    generate_image()
    return render(request, "dashboard/home.html")
from .models import Post

def home(request):
    total_posts = Post.objects.count()

    context = {
        "total_posts": total_posts
    }

    return render(
        request,
        "dashboard/home.html",
        context
    )