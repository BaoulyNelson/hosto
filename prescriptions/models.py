# ============================================================
# Modèle Prescription - Baouly's Hospital
# ============================================================
from django.db import models
from consultations.models import Consultation
from django.utils import timezone


class Prescription(models.Model):
    """Prescription médicale liée à une consultation."""

    consultation      = models.ForeignKey(
        Consultation,
        on_delete=models.CASCADE,
        verbose_name="Consultation"
    )
    prescription      = models.TextField(
        verbose_name="Prescription",
        help_text="Médicaments, posologie et instructions"
    )
    date_prescription = models.DateField(
        default=timezone.now,
        verbose_name="Date de prescription"
    )

    class Meta:
        verbose_name        = "Prescription"
        verbose_name_plural = "Prescriptions"
        ordering            = ['-date_prescription']

    def __str__(self):
        return f"Prescription du {self.date_prescription} – {self.consultation.patient.nom_complet()}"

    def patient(self):
        """Accès rapide au patient via la consultation."""
        return self.consultation.patient

    def medecin(self):
        """Accès rapide au médecin via la consultation."""
        return self.consultation.medecin
