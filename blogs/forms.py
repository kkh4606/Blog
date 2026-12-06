from django import forms
from .models import Blog, PostComment


class PostForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ["title", "content"]
        widgets = {"content": forms.Textarea(attrs={"cols": 80})}


class PostCommentForm(forms.ModelForm):
    class Meta:
        model = PostComment
        fields = ["content"]
        labels = {"content": "Comment"}
        widgets = {"content": forms.Textarea(attrs={"cols": 80})}
