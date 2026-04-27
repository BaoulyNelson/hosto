# ============================================================
# URLs principales - Baouly's Hospital
# ============================================================
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from core.views import TableauDeBord,accueil  

urlpatterns = [
    path('admin/', admin.site.urls),
    # '/' devient le dispatch, plus le tableau de bord directement
    path('', accueil, name='accueil'),
    # Tableau de bord accessible via une URL dédiée
    path('dashboard/', TableauDeBord.as_view(), name='tableau_de_bord'),


    path('deconnexion/', auth_views.LogoutView.as_view(), name='logout'),
    path('patients/',      include('patients.urls',      namespace='patients')),
    path('medecins/',      include('medecins.urls',      namespace='medecins')),
    path('dossiers/',      include('dossiers.urls',      namespace='dossiers')),
    path('consultations/', include('consultations.urls', namespace='consultations')),
    path('prescriptions/', include('prescriptions.urls', namespace='prescriptions')),
    path('core/', include('core.urls', namespace='core')),
    path('registration/', include('registration.urls', namespace='registration')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
