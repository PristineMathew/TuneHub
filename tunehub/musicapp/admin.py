from django.contrib import admin
from musicapp.models import Song

# Register your models here.
class SongAdmin(admin.ModelAdmin):
    list_display=('title','artist','category','duration')
admin.site.register(Song,SongAdmin)













# USER NAME= PRISTINE
# PASSWORD= ADMIN