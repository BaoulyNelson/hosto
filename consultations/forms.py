# ============================================================
# Formulaires Consultation - Baouly's Hospital
# ============================================================
from django import forms
from django.utils import timezone
from .models import Consultation
from patients.models import Patient
from medecins.models import Medecin
from dossiers.models import Dossier


class FormulaireConsultation(forms.ModelForm):
    """Formulaire d'enregistrement d'une consultation."""

    class Meta:
        model  = Consultation
        fields = ['patient', 'medecin', 'dossier', 'poids', 'hauteur', 'diagnostic', 'date_consultation']
        widgets = {
            'patient':           forms.Select(attrs={'class': 'form-select', 'id': 'id_patient'}),
            'medecin':           forms.Select(attrs={'class': 'form-select'}),
            'dossier':           forms.Select(attrs={'class': 'form-select', 'id': 'id_dossier'}),
            'poids':             forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: 70.5',
                'step': '0.01', 'min': '1', 'max': '500'
            }),
            'hauteur':           forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: 175.0',
                'step': '0.01', 'min': '30', 'max': '300'
            }),
            'diagnostic':        forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Décrivez le diagnostic du patient...'
            }),
            'date_consultation': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date'},
                format='%Y-%m-%d'
            ),
        }
        labels = {
            'patient':           'Patient',
            'medecin':           'Médecin traitant',
            'dossier':           'Dossier médical',
            'poids':             'Poids (kg)',
            'hauteur':           'Taille (cm)',
            'diagnostic':        'Diagnostic',
            'date_consultation': 'Date de la consultation',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient'].queryset        = Patient.objects.order_by('nom', 'prenom')
        self.fields['medecin'].queryset        = Medecin.objects.order_by('specialite', 'nom')
        self.fields['dossier'].queryset        = Dossier.objects.select_related('patient').order_by('-date_enregistrement')
        self.fields['patient'].empty_label     = "-- Sélectionner un patient --"
        self.fields['medecin'].empty_label     = "-- Sélectionner un médecin --"
        self.fields['dossier'].empty_label     = "-- Sélectionner un dossier --"
        # Date par défaut = aujourd'hui
        self.fields['date_consultation'].initial = timezone.now().date()

    def clean(self):
        """Vérifie que le dossier appartient bien au patient sélectionné."""
        donnees  = super().clean()
        patient  = donnees.get('patient')
        dossier  = donnees.get('dossier')

        if patient and dossier and dossier.patient != patient:
            raise forms.ValidationError(
                "⚠️ Le dossier sélectionné n'appartient pas au patient choisi."
            )
        return donnees
