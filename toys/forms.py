from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Toy


class ToyForm(forms.ModelForm):
    class Meta:
        model = Toy
        fields = ['name', 'category', 'description', 'price', 'stock', 'image']
        widgets = {'description': forms.Textarea(attrs={'rows': 3})}

    def clean_image(self):
        image = self.cleaned_data['image']
        if image and not image.startswith('https://'):
            raise forms.ValidationError('Enter an HTTPS image URL.')
        return image


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class CheckoutForm(forms.Form):
    address = forms.CharField(max_length=400, widget=forms.Textarea(attrs={'rows': 3}))
