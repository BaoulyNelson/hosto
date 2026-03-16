# ============================================================
# Formulaires Dossier - Baouly's Hospital
# ============================================================
from django import forms
from .models import Dossier
from patients.models import Patient


class FormulaireDossier(forms.ModelForm):
    """Formulaire de création d'un dossier médical."""

    class Meta:
        model  = Dossier
        fields = ['patient', 'notes']
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-select'}),
            'notes':   forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Notes générales sur le dossier (optionnel)...'
            }),
        }
        labels = {
            'patient': 'Patient concerné',
            'notes':   'Notes générales',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Trier les patients par nom
        self.fields['patient'].queryset = Patient.objects.order_by('nom', 'prenom')
        self.fields['patient'].empty_label = "-- Sélectionner un patient --"
