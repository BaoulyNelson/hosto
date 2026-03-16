from django.contrib.auth import views as auth_views
from django.urls import path
from .views import ConfirmerDeconnexion, Inscription, ModifierProfil, Profil

app_name = 'registration'

urlpatterns = [
    path('connexion/',  auth_views.LoginView.as_view(
    template_name='registration/connexion.html',
    redirect_authenticated_user=True,
), name='connexion'),
    path('deconnexion/',           auth_views.LogoutView.as_view(), name='deconnexion'),
    path('deconnexion/confirmer/', ConfirmerDeconnexion.as_view(),  name='confirmer_deconnexion'),
    path('inscription/',           Inscription.as_view(),           name='inscription'),
    path('profil/',                Profil.as_view(),                name='profil'),
    path('profil/modifier/',       ModifierProfil.as_view(),        name='modifier_profil'),
]

