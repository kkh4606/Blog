from django import forms
from .models import Blog


class PostForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ["content"]
        labels = {"content": ""}
        widgets = {"content": forms.Textarea(attrs={"cols": 80})}
