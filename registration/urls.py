from django.contrib.auth import views as auth_views
from django.urls import path
from .views import (
    ConfirmerDeconnexion,
    Inscription,
    ModifierProfil,
    Profil,
    RedirectionApresConnexion,
)

app_name = "registration"

urlpatterns = [
    path("connexion/", auth_views.LoginView.as_view(template_name="registration/connexion.html",), name="connexion"),
    path("redirection/", RedirectionApresConnexion.as_view(), name="redirection_apres_connexion"),
    path("deconnexion/", auth_views.LogoutView.as_view(), name="deconnexion"),
    path("deconnexion/confirmer/", ConfirmerDeconnexion.as_view(), name="confirmer_deconnexion"),
    path("inscription/", Inscription.as_view(), name="inscription"),
    path("profil/", Profil.as_view(), name="profil"),
    path("profil/modifier/", ModifierProfil.as_view(), name="modifier_profil"),
    # ── Gestion des mots de passe ──────────────────────────────
    path("mot-de-passe/modifier/", auth_views.PasswordChangeView.as_view(template_name="registration/modifier_mot_de_passe.html", success_url="/registration/mot-de-passe/modifier/succes/"), name="modifier_mot_de_passe"),
    path("mot-de-passe/modifier/succes/", auth_views.PasswordChangeDoneView.as_view(template_name="registration/mot_de_passe_modifie.html"), name="mot_de_passe_modifie"),
    path("mot-de-passe/reinitialiser/", auth_views.PasswordResetView.as_view(template_name="registration/reinitialiser_mot_de_passe.html", email_template_name="registration/email_reinitialisation.txt", subject_template_name="registration/email_reinitialisation_sujet.txt", success_url="/registration/mot-de-passe/reinitialiser/envoye/"), name="reinitialiser_mot_de_passe"),
    path("mot-de-passe/reinitialiser/envoye/", auth_views.PasswordResetDoneView.as_view(template_name="registration/reinitialisation_envoyee.html"), name="reinitialisation_envoyee"),
    path("mot-de-passe/reinitialiser/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(template_name="registration/confirmer_reinitialisation.html", success_url="/registration/mot-de-passe/reinitialiser/termine/"), name="confirmer_reinitialisation"),
    path("mot-de-passe/reinitialiser/termine/", auth_views.PasswordResetCompleteView.as_view(template_name="registration/reinitialisation_terminee.html"), name="reinitialisation_terminee"),
]