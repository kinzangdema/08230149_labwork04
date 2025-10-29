from django.contrib import admin
from .models import LearningJourney, AboutMe

#  Registering Models in Admin

# LearningJourney model admin configuration
@admin.register(LearningJourney)
class LearningJourneyAdmin(admin.ModelAdmin):
    list_display = ('title', 'created')  # Columns to show in the list view
    search_fields = ('title', 'summary', 'content')  # Fields searchable in admin
    readonly_fields = ('created',)  # 'created' field is read-only in admin form

# AboutMe model admin configuration
@admin.register(AboutMe)
class AboutMeAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'contact_email', 'created')  # Columns in list view
    readonly_fields = ('created',)  # 'created' is read-only in admin form
