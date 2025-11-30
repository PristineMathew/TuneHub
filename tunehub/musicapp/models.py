from django.db import models
from django.contrib.auth.models import User

# Create your models here.

category_choices=[
    ('happy','happy'),
    ('sad','sad'),
    ('relax','relax')
]

class Song(models.Model):
    title=models.CharField(max_length=200)
    artist=models.CharField(max_length=200)
    category=models.CharField(max_length=20, choices=category_choices)
    duration=models.CharField(max_length=20)
    audio_file=models.FileField(upload_to='songs')
    song_image=models.ImageField(upload_to='song_images',default='music/music.png')

    def __str__(self):
        return f"{self.title} - {self.artist}"
    
class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    phone=models.CharField(max_length=20,null=True,blank=True)
    profile_pic=models.ImageField(upload_to='profiles',default='profile/default.png')
    bio=models.TextField(null=True,blank=True)