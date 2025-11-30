from django.shortcuts import render,redirect
from django.views import View
from django.db.models import Q
from musicapp.models import Song
from musicapp.forms import UserRegistrationForm,UserLoginForm,ProfileEditForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from musicapp.models import Profile
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required

class HomeView(View):
    def get(self,request):
        category=request.GET.get('category')
        if category:
            songs=Song.objects.filter(category=category)
        else:
            songs=Song.objects.all()
        return render(request,'home.html',{'songs':songs})
    
class SearchView(View):
    def get(self, request):
        query=request.GET.get('q','').strip()
        category=request.GET.get('category','').strip()
        songs = Song.objects.all()
        if query:
            songs=songs.filter(Q(title__icontains=query) | Q(artist__icontains=query))

        if category:
            songs=songs.filter(category__iexact=category)

        return render(request,'home.html',{'songs': songs,'query': query,'category': category})
    
class UserRegisterView(View):
    def get(self,request):
        form=UserRegistrationForm()
        return render(request,'user_register.html',{'form':form})
    
    def post(self,request):
        form=UserRegistrationForm(request.POST)
        if form.is_valid():
            user=User.objects.create_user(**form.cleaned_data)
            Profile.objects.create(user=user) 
            messages.success(request,'Registration completed successfully')
            return redirect('login_view')
        else:
            messages.warning(request,'Data is not valid, try again')
            return redirect('register_view')

class UserLoginView(View):
    def get(self,request):
        form=UserLoginForm()
        return render(request,'user_login.html',{'form':form})
    
    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')
        res=authenticate(request,username=username,password=password)
        if res:
            login(request,res)
            messages.success(request,'Login Successfull')
            return redirect("home_view")
        else:
            messages.warning(request,'Login Failed')
            return redirect('login_view')
        
class UserLogoutView(View):
    def get(self,request):
        logout(request)
        return redirect("login_view")

@method_decorator(login_required, name='dispatch')
class UserProfileView(View):
    def get(self, request):
        profile, created = Profile.objects.get_or_create(user=request.user)
        return render(request, 'user_profile.html', {'profile': profile})
    
@method_decorator(login_required, name='dispatch')
class ProfileEditView(View):
    def get(self, request):
        profile = Profile.objects.get(user=request.user)
        form = ProfileEditForm(instance=profile)
        return render(request, 'profile_edit.html', {'form': form})

    def post(self, request):
        profile = Profile.objects.get(user=request.user)
        form = ProfileEditForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('profile_view')
        else:
            messages.error(request, "Something went wrong.")
            return render(request, 'profile_edit.html', {'form': form})
    



# class SearchView(View):
#     def get(self,request):
#         query=request.GET.get('q','').strip()
#         songs=[]
#         if query:
#             songs = Song.objects.filter(
#             Q(title__icontains=query) | Q(artist__icontains=query))
#         return render(request,'home.html',{'songs':songs,'query':query})
