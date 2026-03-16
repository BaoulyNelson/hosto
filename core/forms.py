from django import forms
from .models import Contact


class FormulaireContact(forms.ModelForm):
    class Meta:
        model   = Contact
        fields  = ('nom', 'telephone', 'email', 'type_demande', 'message')
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }