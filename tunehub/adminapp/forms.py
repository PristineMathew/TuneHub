from django import forms
from musicapp.models import Song

class SongForm(forms.ModelForm):
    class Meta:
        model = Song
        fields = ["title", "artist", "category", "duration", "audio_file", "song_image"]