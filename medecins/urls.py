# ============================================================
# URLs Médecin - Baouly's Hospital  (CBV)
# ============================================================
from django.urls import path
from .views import (
    ListeMedecins,
    DetailMedecin,
    CreerMedecin,
    ModifierMedecin,
    SupprimerMedecin,
)

app_name = 'medecins'

urlpatterns = [
    path('',                    ListeMedecins.as_view(),    name='liste_medecins'),
    path('<int:pk>/',           DetailMedecin.as_view(),    name='detail_medecin'),
    path('nouveau/',            CreerMedecin.as_view(),     name='creer_medecin'),
    path('<int:pk>/modifier/',  ModifierMedecin.as_view(),  name='modifier_medecin'),
    path('<int:pk>/supprimer/', SupprimerMedecin.as_view(), name='supprimer_medecin'),
]