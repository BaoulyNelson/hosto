# ============================================================
# Formulaires Patient - Baouly's Hospital
# ============================================================
from django import forms
from .models import Patient


class FormulairePatient(forms.ModelForm):
    """Formulaire de création et modification d'un patient."""

    class Meta:
        model  = Patient
        fields = ['nom', 'prenom', 'sexe', 'telephone', 'adresse']
        widgets = {
            'nom':       forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du patient'}),
            'prenom':    forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom du patient'}),
            'sexe':      forms.Select(attrs={'class': 'form-select'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 509-3456-7890'}),
            'adresse':   forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Adresse complète'}),
        }
        labels = {
            'nom':       'Nom',
            'prenom':    'Prénom',
            'sexe':      'Sexe',
            'telephone': 'Téléphone',
            'adresse':   'Adresse',
        }

    def clean_nom(self):
        """Validation du nom : première lettre en majuscule."""
        nom = self.cleaned_data.get('nom', '')
        return nom.strip().upper()

    def clean_prenom(self):
        """Validation du prénom."""
        prenom = self.cleaned_data.get('prenom', '')
        return prenom.strip().title()
