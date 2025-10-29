from django.shortcuts import render
from .models import LearningJourney, AboutMe

# ------------------------ Views ------------------------

def index(request):
    """
    Index view for the Learning Journey.
    - Fetches all LearningJourney entries from the database.
    - Renders 'index.html' with context {'journeys': journeys}.
    """
    journeys = LearningJourney.objects.all()
    return render(request, 'index.html', {'journeys': journeys})

def about_me(request):
    """
    About Me view.
    - Fetches the first AboutMe profile entry (admin-managed).
    - Renders 'aboutme.html' with context {'profile': profile}.
    """
    profile = AboutMe.objects.first()
    return render(request, 'aboutme.html', {'profile': profile})
