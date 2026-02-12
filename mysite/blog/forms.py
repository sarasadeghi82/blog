from django import forms
from .models import Comments , Profile


class CommentForm(forms.ModelForm):
    class Meta:
        model= Comments
        fields="__all__"
        exclude=['post']
        labels = {
        "user_name": "your name",
        "comment": "add comment",
        }
        widgets = {
            "rating": forms.NumberInput(attrs={"min": 1, "max": 5}),
        }

class HomeForm(forms.ModelForm):
    class Meta:
        model= Profile
        fields="__all__"
        labels={
            "user":"your name",
            "image":"add profile",
            "theme_preference":"write sth about yourself",
        }
        widgets = {
        "image": forms.FileInput()
          }




