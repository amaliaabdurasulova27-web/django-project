from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, PasswordChangeForm
from django import forms
from django.contrib.auth.models import User
from .models import Comment, Profile


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={
        'class': 'form-control'  # класс который может задать стили форме
    }))

    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'  # класс который может задать стили форме
    }))


class RegisterUserForm(UserCreationForm):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={
        'class': 'form-control'  # класс который может задать стили форме
    }))

    password1 = forms.CharField(label='Придумайте пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'  # класс который может задать стили форме
    }))

    password2 = forms.CharField(label='Подтвердите пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'  # класс который может задать стили форме
    }))

    first_name = forms.CharField(label='Ваше имя', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    last_name = forms.CharField(label='Ваша фамилия', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    email = forms.EmailField(label='Ваша почта', widget=forms.EmailInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'username', 'password1', 'password2')


class CommentForm(forms.ModelForm):
    text = forms.CharField(label='оставить коментарий', widget=forms.Textarea(attrs={
        'class': 'form-control text-light'
    }))

    class Meta:
        model = Comment
        fields = ('text',)


class UserDataChangeForm(forms.ModelForm):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    first_name = forms.CharField(label='Имя', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    last_name = forms.CharField(label='Фамилия', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    email = forms.EmailField(label='Почта', widget=forms.EmailInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = User
        fields = ('username', 'first_name','last_name', 'email')


class ProfileChangeForm(forms.ModelForm):
    photo = forms.ImageField(required=False, label='Фото профиля', widget=forms.FileInput(attrs={
        'class': 'form-control'
    }))

    about = forms.CharField(required=False, label='О себе', widget=forms.Textarea(attrs={
        'class': 'form-control',
        'style': 'height:100px'
    }))

    class Meta:
        model = Profile
        fields = ('photo', 'about')



class UserChangePasswordForm(PasswordChangeForm):
    old_password = forms.CharField(label='Текущий пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    new_password1 = forms.CharField(label='Введите новый пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    new_password2 = forms.CharField(label='Подтвердите новый пароль новый пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))