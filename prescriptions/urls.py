# ============================================================
# URLs Prescription - Baouly's Hospital  (CBV)
# ============================================================
from django.urls import path
from .views import (
    ListePrescriptions,
    DetailPrescription,
    CreerPrescription,
    ModifierPrescription,
    SupprimerPrescription,
)

app_name = 'prescriptions'

urlpatterns = [
    path('',                      ListePrescriptions.as_view(),    name='liste_prescriptions'),
    path('<int:pk>/',             DetailPrescription.as_view(),    name='detail_prescription'),
    path('nouvelle/',             CreerPrescription.as_view(),     name='creer_prescription'),
    path('<int:pk>/modifier/',    ModifierPrescription.as_view(),  name='modifier_prescription'),
    path('<int:pk>/supprimer/',   SupprimerPrescription.as_view(), name='supprimer_prescription'),
]