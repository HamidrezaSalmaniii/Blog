from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        exclude = ["post"]
        labels = {
            "user_name":"User Name",
            "eamil_addres":"Email Address",
            "text":"Your Comment"
        }