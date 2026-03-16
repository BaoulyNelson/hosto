from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User


class FormulaireInscription(UserCreationForm):
    email      = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True, label='Prénom')
    last_name  = forms.CharField(max_length=50, required=True, label='Nom')

    class Meta:
        model  = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


        
class FormulaireModifierProfil(forms.ModelForm):
    email      = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True, label='Prénom')
    last_name  = forms.CharField(max_length=50, required=True, label='Nom')

    class Meta:
        model  = User
        fields = ('first_name', 'last_name', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'