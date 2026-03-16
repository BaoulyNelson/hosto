# ============================================================
# Modèle Dossier Médical - Baouly's Hospital
# ============================================================
from django.db import models
from patients.models import Patient
import uuid


def generer_code_dossier():
    """Génère un code unique pour le dossier (ex: DOS-A1B2C3)."""
    return f"DOS-{uuid.uuid4().hex[:6].upper()}"


class Dossier(models.Model):
    """Dossier médical d'un patient."""

    code                = models.CharField(
        max_length=20,
        unique=True,
        default=generer_code_dossier,
        verbose_name="Code Dossier"
    )
    patient             = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        verbose_name="Patient"
    )
    date_enregistrement = models.DateField(
        auto_now_add=True,
        verbose_name="Date d'enregistrement"
    )
    notes               = models.TextField(
        blank=True,
        null=True,
        verbose_name="Notes générales"
    )

    class Meta:
        verbose_name        = "Dossier Médical"
        verbose_name_plural = "Dossiers Médicaux"
        ordering            = ['-date_enregistrement']

    def __str__(self):
        return f"{self.code} – {self.patient.nom_complet()}"

    def nombre_consultations(self):
        """Retourne le nombre de consultations dans ce dossier."""
        return self.consultation_set.count()
