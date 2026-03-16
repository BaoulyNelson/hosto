"""
URL configuration for hopital_baouly project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# ============================================================
# URLs principales - Baouly's Hospital
# ============================================================
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core.views import TableauDeBord


urlpatterns = [
    path('admin/',           admin.site.urls),
    path('',                 include('core.urls')),
    path('tableau_de_bord/', TableauDeBord.as_view(), name='tableau_de_bord'),
    path('patients/',        include('patients.urls')),
    path('medecins/',        include('medecins.urls')),
    path('dossiers/',        include('dossiers.urls')),
    path('consultations/',   include('consultations.urls')),
    path('prescriptions/',   include('prescriptions.urls')),
    path('registration/',    include('registration.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

