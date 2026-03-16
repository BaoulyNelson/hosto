# ============================================================
# Modèle Consultation - Baouly's Hospital
# ============================================================
from django.db import models
from patients.models import Patient
from medecins.models import Medecin
from dossiers.models import Dossier


class Consultation(models.Model):
    """Consultation médicale enregistrée dans un dossier."""

    patient           = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        verbose_name="Patient"
    )
    medecin           = models.ForeignKey(
        Medecin,
        on_delete=models.CASCADE,
        verbose_name="Médecin traitant"
    )
    dossier           = models.ForeignKey(
        Dossier,
        on_delete=models.CASCADE,
        verbose_name="Dossier médical"
    )
    poids             = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Poids (kg)",
        help_text="Poids en kilogrammes"
    )
    hauteur           = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Taille (cm)",
        help_text="Taille en centimètres"
    )
    diagnostic        = models.TextField(verbose_name="Diagnostic")
    date_consultation = models.DateField(verbose_name="Date de consultation")

    class Meta:
        verbose_name        = "Consultation"
        verbose_name_plural = "Consultations"
        ordering            = ['-date_consultation']

    def __str__(self):
        return f"Consultation – {self.patient.nom_complet()} le {self.date_consultation}"

    def imc(self):
        """Calcule l'Indice de Masse Corporelle (IMC)."""
        try:
            hauteur_m = float(self.hauteur) / 100
            return round(float(self.poids) / (hauteur_m ** 2), 2)
        except (ZeroDivisionError, TypeError):
            return None

    def interpretation_imc(self):
        """Retourne l'interprétation de l'IMC."""
        valeur = self.imc()
        if valeur is None:
            return "–"
        if valeur < 18.5:
            return "Insuffisance pondérale"
        elif valeur < 25:
            return "Poids normal"
        elif valeur < 30:
            return "Surpoids"
        else:
            return "Obésité"
