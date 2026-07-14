from django.db import models
from django.conf import settings


# Genre Choices
GENRE_CHOICES = [
    ('Action', 'Action'),
    ('Comedy', 'Comedy'),
    ('Drama', 'Drama'),
    ('Romance', 'Romance'),
    ('Thriller', 'Thriller'),
    ('Horror', 'Horror'),
    ('Sci-Fi', 'Sci-Fi'),
]


# Language Choices
LANGUAGE_CHOICES = [
    ('Telugu', 'Telugu'),
    ('Tamil', 'Tamil'),
    ('Hindi', 'Hindi'),
    ('Kannada', 'Kannada'),
    ('Malayalam', 'Malayalam'),
]


class Movie(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES
    )

    language = models.CharField(
        max_length=20,
        choices=LANGUAGE_CHOICES
    )

    duration = models.PositiveIntegerField(
        help_text="Duration in minutes"
    )

    director = models.CharField(max_length=100)

    cast = models.TextField()

    release_year = models.PositiveIntegerField()

    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1
    )

    trailer = models.URLField(
        blank=True,
        help_text="Trailer URL (Optional)"
    )

    youtube_id = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text="Paste only the YouTube Video ID (Example: dQw4w9WgXcQ)"
    )

    poster = models.ImageField(upload_to="posters/")

    banner = models.ImageField(upload_to="banners/")

    # Local video (optional)
    video_file = models.FileField(upload_to="videos/",blank=True,null=True)

    views = models.PositiveIntegerField(default=0)

    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,null=True,blank=True)

    status = models.CharField(max_length=20,default="Pending",
        choices=[
            ("Pending", "Pending"),
            ("Approved", "Approved"),
            ("Rejected", "Rejected"),
        ]
    )

    community_guidelines = models.BooleanField(default=False,help_text="Uploader accepted community guidelines.")

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

def __str__(self):
        return self.title


class Favorite(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)

    movie = models.ForeignKey(Movie,on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"


class WatchHistory(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)

    movie = models.ForeignKey(Movie,on_delete=models.CASCADE)

    watched_at = models.DateTimeField(auto_now=True)

    last_position = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"