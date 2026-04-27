# ============================================================
# URLs Patient - Baouly's Hospital  (CBV)
# ============================================================
from django.urls import path
from .views import (
    ListePatients,
    DetailPatient,
    CreerPatient,
    ModifierPatient,
    SupprimerPatient,
    EspacePatient,
    DetailConsultationPatient,
)

app_name = 'patients'

urlpatterns = [
    path('',                    ListePatients.as_view(),    name='liste_patients'),
    path('<int:pk>/',           DetailPatient.as_view(),    name='detail_patient'),
    path('nouveau/',            CreerPatient.as_view(),     name='creer_patient'),
    path('<int:pk>/modifier/',  ModifierPatient.as_view(),  name='modifier_patient'),
    path('<int:pk>/supprimer/', SupprimerPatient.as_view(), name='supprimer_patient'),
    # Espace patient
    path('mon-espace/',                          EspacePatient.as_view(),              name='espace_patient'),
    path('mon-espace/consultation/<int:pk>/',    DetailConsultationPatient.as_view(),  name='detail_consultation_patient'),
    
    ]
