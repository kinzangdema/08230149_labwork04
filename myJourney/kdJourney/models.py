from django.db import models

# ------------------------ LearningJourney Model ------------------------
class LearningJourney(models.Model):
    """
    Represents a single learning journey entry.
    Admin can add multiple entries; latest entries are shown first.
    """
    title = models.CharField(max_length=200)  # Entry title
    summary = models.TextField(help_text="Short summary (shown on index).")  # Brief overview
    content = models.TextField(help_text="Full description of your learning journey (steps, courses, reflections).")  # Detailed content
    created = models.DateTimeField(auto_now_add=True)  # Automatically set creation timestamp

    class Meta:
        ordering = ['-created']  # Latest entries appear first

    def __str__(self):
        return f"{self.title} ({self.created.date()})"  # String representation

# ------------------------ AboutMe Model ------------------------
class AboutMe(models.Model):
    """
    Stores profile information about the admin/author.
    Ideally, only one profile entry is active.
    """
    full_name = models.CharField(max_length=100)  # Full name
    bio = models.TextField(help_text="Short bio about yourself, background, interests.")  # Biography
    contact_email = models.EmailField(blank=True, null=True)  # Optional contact email
    created = models.DateTimeField(auto_now_add=True)  # Creation timestamp

    def __str__(self):
        return self.full_name  # String representation
