"""
URL configuration for tunehub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from musicapp import views
from django.conf import settings
from django.conf.urls.static import static
from adminapp import views as adminviews

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.HomeView.as_view(),name="home_view"),
    path('search/',views.SearchView.as_view(),name="search"),
    path('register/',views.UserRegisterView.as_view(),name="register_view"),
    path('login/',views.UserLoginView.as_view(),name="login_view"),
    path('logout/',views.UserLogoutView.as_view(),name="logout_view"),
    path('profile/',views.UserProfileView.as_view(),name="profile_view"),
    path('profile/edit',views.ProfileEditView.as_view(),name="edit_view"),
    path('admin-login',adminviews.AdminLoginView.as_view(),name="adminlogin_view"),
    path('dashboard',adminviews.AdminHomeView.as_view(),name="dashboard_view"),
    path('user',adminviews.UserView.as_view(),name="user_view"),
    path('user/delete/<int:id>',adminviews.DeleteUserView.as_view(),name="delete_user"),
    path('songs/add',adminviews.AddSongView.as_view(), name="add_song"),
    path('song/delete/<int:id>',adminviews.DeleteSongView.as_view(), name="delete_song"),
    path('songs/view',adminviews.ViewSongsView.as_view(), name="view_songs"),
    path('logout',adminviews.LogoutView.as_view(), name="adminlogout_view")

    ]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

