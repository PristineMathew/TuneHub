from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from musicapp.models import Song
from django.views import View
from adminapp.forms import SongForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout

class AdminLoginView(View):
    def get(self,request):
        return render(request,"admin_login.html")

    def post(self,request):
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=authenticate(request,username=username,password=password)
        if user and user.is_superuser:
            login(request,user)
            return redirect("dashboard_view")
        else:
            messages.error(request,"Invalid admin credentials")
            return redirect("adminlogin_view")
@method_decorator(login_required, name='dispatch')
class AdminHomeView(View):
    def get(self,request):
        user_count=User.objects.count()
        song_count=Song.objects.count()
        return render(request,"dashboard.html",{"user_count": user_count,"song_count": song_count})
    
class UserView(View):
    def get(self,request):
        users=User.objects.all()
        return render(request,"users.html",{"users": users})

class DeleteUserView(View):
    def get(self,request,**kwargs):
        user=User.objects.get(id=kwargs.get('id'))
        user.delete()
        return redirect("user_view")

@method_decorator(login_required, name='dispatch')
class AddSongView(View):
    def get(self,request):
        form=SongForm()
        return render(request,'add_song.html',{'form':form})

    def post(self,request):
        form=SongForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"Song added successfully!")
            return redirect('view_songs')
        return render(request,'add_song.html',{'form':form})

@method_decorator(login_required, name='dispatch')
class ViewSongsView(View):
    def get(self,request):
        songs = Song.objects.all()
        return render(request,'view_songs.html',{'songs':songs})

@method_decorator(login_required, name='dispatch')
class DeleteSongView(View):
    def get(self,request,**kwargs):
        song=Song.objects.get(id=kwargs.get('id'))
        song.delete()
        messages.success(request,"Song deleted!")
        return redirect('view_songs')
    
class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect("adminlogin_view")