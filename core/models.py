from django.db import models


class Contact(models.Model):
    TYPE_DEMANDE = [
        ('rdv',          'Prendre un rendez-vous'),
        ('informations', "Demande d'informations"),
        ('resultats',    "Résultats d'examens"),
        ('autre',        'Autre'),
    ]

    nom          = models.CharField(max_length=100)
    telephone    = models.CharField(max_length=20)
    email        = models.EmailField(blank=True)
    type_demande = models.CharField(max_length=20, choices=TYPE_DEMANDE, blank=True)
    message      = models.TextField()
    lu           = models.BooleanField(default=False)
    date_envoi   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_envoi']
        verbose_name = 'Message de contact'
        verbose_name_plural = 'Messages de contact'

    def __str__(self):
        return f"{self.nom} – {self.get_type_demande_display()} ({self.date_envoi:%d/%m/%Y})"