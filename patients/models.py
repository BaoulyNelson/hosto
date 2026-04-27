# ============================================================
# Modèle Patient - Baouly's Hospital
# ============================================================
from django.db import models
from django.contrib.auth.models import User


class Patient(models.Model):
    """Modèle représentant un patient de l'hôpital."""

    CHOIX_SEXE = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]
    user = models.OneToOneField(
        User, on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='patient',
        verbose_name='Compte utilisateur',
    )
    

    nom        = models.CharField(max_length=100, verbose_name="Nom")
    prenom     = models.CharField(max_length=100, verbose_name="Prénom")
    sexe       = models.CharField(max_length=1, choices=CHOIX_SEXE, verbose_name="Sexe")
    telephone  = models.CharField(max_length=20, verbose_name="Téléphone")
    adresse    = models.TextField(verbose_name="Adresse")
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name="Date d'enregistrement")

    class Meta:
        verbose_name        = "Patient"
        verbose_name_plural = "Patients"
        ordering            = ['nom', 'prenom']

    def __str__(self):
        return f"{self.nom} {self.prenom}"

    def nom_complet(self):
        """Retourne le nom complet du patient."""
        return f"{self.nom} {self.prenom}"
