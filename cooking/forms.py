from django import forms
from .models import Post , Comment
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class PostAddForm(forms.ModelForm):
    """Форма для добавления новой статьи от пользователя"""

    class Meta:
        model = Post
        fields = ('title', 'content', 'photo', 'category')
        
        widgets = {
            'title': forms.TextInput(attrs={
                'class': "form-control",
            }),
            'content': forms.Textarea(attrs={
                'class': "form-control",
            }),
            'photo': forms.FileInput(attrs={
                'class': "form-control",
            }),
            'category': forms.Select(attrs={
                'class': "form-select",
            })
        }


class LoginForm(AuthenticationForm):
    username = forms.CharField(
    label='Имя пользователя', 
    max_length=150, 
    widget=forms.TextInput(attrs={
    'class': "form-control",
    }))
    password = forms.CharField(
    label='Пароль', 
    widget=forms.PasswordInput(attrs={
    'class': "form-control",
    }))


class RegistrationForm(UserCreationForm):

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

        
    username = forms.CharField(
    max_length=150, 
    widget=forms.TextInput(attrs={
    'class': "form-control",
    'placeholder': 'Имя пользователя'
    }))
    email = forms.EmailField(
    widget=forms.TextInput(attrs={
    'class': "form-control",
    'placeholder': 'Почта'
    }))
    password1 = forms.CharField(
    max_length=150, 
    widget=forms.PasswordInput(attrs={
    'class': "form-control",
    'placeholder': 'Пароль'
    }))
    password2 = forms.CharField(
    max_length=150, 
    widget=forms.PasswordInput(attrs={
    'class': "form-control",
    'placeholder': 'Пароль повторно'
    }))

class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ('text',)

        widgets = {
            'text': forms.Textarea(attrs={
                'class': "form-control",
                'placeholder': "Текст вашего комментария"
            })
        }

    