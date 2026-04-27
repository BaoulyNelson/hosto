# ============================================================
# Modèle Médecin - Baouly's Hospital
# ============================================================
from django.db import models
from django.contrib.auth.models import User

class Medecin(models.Model):
    """Modèle représentant un médecin de l'hôpital."""

    CHOIX_SEXE = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]

    CHOIX_SPECIALITE = [
        ('generaliste',     'Médecine Générale'),
        ('cardiologie',     'Cardiologie'),
        ('pediatrie',       'Pédiatrie'),
        ('gynecologie',     'Gynécologie-Obstétrique'),
        ('chirurgie',       'Chirurgie Générale'),
        ('neurologie',      'Neurologie'),
        ('orthopédie',      'Orthopédie'),
        ('ophtalmologie',   'Ophtalmologie'),
        ('dermatologie',    'Dermatologie'),
        ('psychiatrie',     'Psychiatrie'),
        ('radiologie',      'Radiologie'),
        ('anesthesiologie', 'Anesthésiologie'),
        ('urgences',        'Médecine d\'Urgence'),
        ('autre',           'Autre'),
    ]
    user = models.OneToOneField(
        User, on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='medecin',
        verbose_name='Compte utilisateur',
    )

    nom        = models.CharField(max_length=100, verbose_name="Nom")
    prenom     = models.CharField(max_length=100, verbose_name="Prénom")
    sexe       = models.CharField(max_length=1, choices=CHOIX_SEXE, verbose_name="Sexe")
    telephone  = models.CharField(max_length=20, verbose_name="Téléphone")
    adresse    = models.TextField(verbose_name="Adresse")
    email      = models.EmailField(unique=True, verbose_name="Email")
    specialite = models.CharField(
        max_length=50,
        choices=CHOIX_SPECIALITE,
        verbose_name="Spécialité"
    )
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name="Date d'enregistrement")

    class Meta:
        verbose_name        = "Médecin"
        verbose_name_plural = "Médecins"
        ordering            = ['specialite', 'nom']

    def __str__(self):
        return f"Dr. {self.nom} {self.prenom} – {self.get_specialite_display()}"

    def nom_complet(self):
        """Retourne le nom complet avec titre."""
        return f"Dr. {self.nom} {self.prenom}"
