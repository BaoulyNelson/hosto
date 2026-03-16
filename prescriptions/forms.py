# ============================================================
# Formulaires Prescription - Baouly's Hospital
# ============================================================
from django import forms
from django.utils import timezone
from .models import Prescription
from consultations.models import Consultation


class FormulairePrescription(forms.ModelForm):
    """Formulaire d'enregistrement d'une prescription."""

    class Meta:
        model  = Prescription
        fields = ['consultation', 'prescription', 'date_prescription']
        widgets = {
            'consultation':      forms.Select(attrs={'class': 'form-select'}),
            'prescription':      forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 7,
                'placeholder': (
                    'Exemple :\n'
                    '1. Paracétamol 500mg – 3x/jour pendant 5 jours\n'
                    '2. Amoxicilline 500mg – 2x/jour pendant 7 jours\n'
                    '3. Repos complet pendant 3 jours'
                )
            }),
            'date_prescription': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date'},
                format='%Y-%m-%d'
            ),
        }
        labels = {
            'consultation':      'Consultation concernée',
            'prescription':      'Prescription médicale',
            'date_prescription': 'Date de prescription',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['consultation'].queryset = (
            Consultation.objects
            .select_related('patient', 'medecin')
            .order_by('-date_consultation')
        )
        self.fields['consultation'].empty_label = "-- Sélectionner une consultation --"
        self.fields['date_prescription'].initial = timezone.now().date()
