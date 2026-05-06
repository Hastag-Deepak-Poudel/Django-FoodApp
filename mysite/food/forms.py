from django import forms
from .models import Post
 
class AddItem(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["food_name","food_desc","food_price","food_image"]
