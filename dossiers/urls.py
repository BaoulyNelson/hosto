# ============================================================
# URLs Dossier Médical - Baouly's Hospital  (CBV)
# ============================================================
from django.urls import path
from .views import (
    ListeDossiers,
    DetailDossier,
    CreerDossier,
    ModifierDossier,
    SupprimerDossier,
    RechercherDossierPatient,
)

app_name = 'dossiers'

urlpatterns = [
    path('',                    ListeDossiers.as_view(),              name='liste_dossiers'),
    path('<int:pk>/',           DetailDossier.as_view(),              name='detail_dossier'),
    path('nouveau/',            CreerDossier.as_view(),               name='creer_dossier'),
    path('<int:pk>/modifier/',  ModifierDossier.as_view(),            name='modifier_dossier'),
    path('<int:pk>/supprimer/', SupprimerDossier.as_view(),           name='supprimer_dossier'),
    path('recherche/',          RechercherDossierPatient.as_view(),   name='rechercher_dossier_patient'),
]