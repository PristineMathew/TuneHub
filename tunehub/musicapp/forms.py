from django import forms
from django.contrib.auth.models import User
from musicapp.models import Profile

class UserRegistrationForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email','password']
        widgets={
            'username':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter your Name here'}),
            'email':forms.EmailInput(attrs={'class':'form-control','placeholder':'Enter your Email here'}),
            'password':forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter your Password here'})
        }

class UserLoginForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password']
        widgets={
            'username':forms.TextInput(attrs={'class':'form-control','placeholder':'Name'}),
            'password':forms.PasswordInput(attrs={'class':'form-control','placeholder':'Password'})
        }

class ProfileEditForm(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['phone','profile_pic','bio']
        widgets={
            'phone':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter Your Number:'}),
            'bio':forms.Textarea(attrs={'class':'form-control','placeholder':'Bio:'})
        }