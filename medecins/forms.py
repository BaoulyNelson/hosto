# ============================================================
# Formulaires Médecin - Baouly's Hospital
# ============================================================
from django import forms
from .models import Medecin


class FormulaireMedecin(forms.ModelForm):
    """Formulaire de création et modification d'un médecin."""

    class Meta:
        model  = Medecin
        fields = ['nom', 'prenom', 'sexe', 'telephone', 'adresse', 'email', 'specialite']
        widgets = {
            'nom':        forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'prenom':     forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'sexe':       forms.Select(attrs={'class': 'form-select'}),
            'telephone':  forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Téléphone'}),
            'adresse':    forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'email':      forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@exemple.com'}),
            'specialite': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean_nom(self):
        return self.cleaned_data.get('nom', '').strip().upper()

    def clean_prenom(self):
        return self.cleaned_data.get('prenom', '').strip().title()
