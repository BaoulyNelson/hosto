from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('',          views.accueil,      name='accueil'),
    path('a-propos/', views.a_propos,     name='a_propos'),
    path('services/', views.services,     name='services'),
    path('nos-medecins/', views.nos_medecins, name='nos_medecins'),  # ← nos-medecins
    path('contact/',  views.contact,      name='contact'),
    path('tableau_de_bord/',   views.TableauDeBord.as_view(),    name='tableau_de_bord'),
    
]