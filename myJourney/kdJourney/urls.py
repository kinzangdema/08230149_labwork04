from django.urls import path
from . import views

app_name = 'kdJourney'  # Namespacing URLs for this app

# URL Patterns 
urlpatterns = [
    path('', views.index, name='index'),          # Home page: shows the learning journey entries
    path('about/', views.about_me, name='about_me'),  # About Me page: shows profile information
]
