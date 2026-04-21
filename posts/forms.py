from django import forms
from .models import Post, Comment
from django.contrib.auth.models import User


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 2,
                'class': 'w-full bg-gray-50 rounded-lg p-3 border-none focus:ring-2 focus:ring-blue-500 resize-none',
                'placeholder': "What's on your mind, Tanbir?"
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'hidden'  # 🔥 important for icon upload
            })
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'w-full bg-gray-50 rounded-xl p-3 border border-gray-200 focus:ring-2 focus:ring-blue-500 focus:outline-none resize-none', 
                'rows': 2,
                'placeholder': "Write a comment or reply..."
            })
        }