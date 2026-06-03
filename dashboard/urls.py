from django.urls import path
from .views import home, generate_post

urlpatterns = [
    path('', home, name='home'),
    path('generate-post/', generate_post, name='generate_post'),
]