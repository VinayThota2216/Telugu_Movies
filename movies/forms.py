from django import forms
from .models import Movie


class MovieUploadForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = [
            "title",
            "description",
            "video_file",
            "youtube_id",
        ]