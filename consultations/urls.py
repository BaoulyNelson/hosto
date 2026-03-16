# ============================================================
# URLs Consultation - Baouly's Hospital  (CBV)
# ============================================================
from django.urls import path
from .views import (
    ListeConsultations,
    DetailConsultation,
    CreerConsultation,
    ModifierConsultation,
    SupprimerConsultation,
    DossierParPatient,
)

app_name = 'consultations'

urlpatterns = [
    path('',                    ListeConsultations.as_view(),   name='liste_consultations'),
    path('<int:pk>/',           DetailConsultation.as_view(),   name='detail_consultation'),
    path('nouvelle/',           CreerConsultation.as_view(),    name='creer_consultation'),
    path('<int:pk>/modifier/',  ModifierConsultation.as_view(), name='modifier_consultation'),
    path('<int:pk>/supprimer/', SupprimerConsultation.as_view(),name='supprimer_consultation'),
    path('ajax/dossiers/',      DossierParPatient.as_view(),    name='dossiers_par_patient'),
]