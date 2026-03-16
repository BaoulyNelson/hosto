# ============================================================
# Vues publiques - Baouly's Hospital
# Pages accessibles sans authentification
# ============================================================
from django.shortcuts import render
from django.urls import reverse_lazy
from dossiers.models import Dossier
from medecins.models import Medecin
from patients.models import Patient
from consultations.models import Consultation
from medecins.models import Medecin
from django.contrib             import messages
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from django.shortcuts import render,redirect
from django.views.generic       import (TemplateView,)
from .forms import FormulaireContact
CHOIX_SPECIALITE = Medecin.CHOIX_SPECIALITE

# views.py
def accueil(request):
    """Page d'accueil publique de l'hôpital."""

    # Dictionnaire pour associer icônes et couleurs à chaque spécialité
    icones_et_couleurs = {
        'generaliste':     {"icon":"bi-stethoscope","bg":"#e3f2fd","color":"#1565c0"},
        'cardiologie':     {"icon":"bi-heart-pulse","bg":"#fce4ec","color":"#c62828"},
        'pediatrie':       {"icon":"bi-emoji-smile","bg":"#f3e5f5","color":"#7b1fa2"},
        'gynecologie':     {"icon":"bi-gender-female","bg":"#fce4ec","color":"#e91e63"},
        'chirurgie':       {"icon":"bi-scissors","bg":"#e8f5e9","color":"#2e7d32"},
        'neurologie':      {"icon":"bi-brain","bg":"#e0f7fa","color":"#00796b"},
        'orthopédie':      {"icon":"bi-body-text","bg":"#fff3e0","color":"#f57c00"},
        'ophtalmologie':   {"icon":"bi-eye","bg":"#f3e5f5","color":"#6a1b9a"},
        'dermatologie':    {"icon":"bi-droplet","bg":"#fce4ec","color":"#ad1457"},
        'psychiatrie':     {"icon":"bi-person-lines-fill","bg":"#ede7f6","color":"#4527a0"},
        'radiologie':      {"icon":"bi-camera","bg":"#fff3e0","color":"#ef6c00"},
        'anesthesiologie': {"icon":"bi-droplet-half","bg":"#e0f7fa","color":"#006064"},
        'urgences':        {"icon":"bi-activity","bg":"#fff3e0","color":"#e65100"},
        'autre':           {"icon":"bi-question-circle","bg":"#eeeeee","color":"#616161"},
    }

    # Transformer CHOIX_SPECIALITE en liste de dicts avec couleurs/icônes
    services_data = [
        {
            "code": code,
            "label": label,
            "icon": icones_et_couleurs.get(code, {}).get("icon", "bi-question-circle"),
            "bg": icones_et_couleurs.get(code, {}).get("bg", "#ffffff"),
            "color": icones_et_couleurs.get(code, {}).get("color", "#000000"),
        }
        for code, label in CHOIX_SPECIALITE
    ]

    contexte = {
        "total_medecins": Medecin.objects.count(),
        "total_patients": Patient.objects.count(),
        "total_consultations": Consultation.objects.count(),
        "medecins_vedettes": Medecin.objects.order_by("specialite")[:6],
        "services_data": services_data,
        "titre": "Bienvenue",
    }
    return render(request, "core/accueil.html", contexte)


# ──────────────────────────────────────────────
# 6. Tableau de bord
# ──────────────────────────────────────────────
class TableauDeBord(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'tableau_de_bord.html'

    def test_func(self):
        return self.request.user.is_staff

    def handle_no_permission(self):
        return redirect(reverse_lazy('core:accueil'))

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['total_patients']      = Patient.objects.count()
        ctx['total_medecins']      = Medecin.objects.count()
        ctx['total_consultations'] = Consultation.objects.count()
        ctx['total_dossiers']      = Dossier.objects.count()
        ctx['derniers_patients']   = Patient.objects.order_by('-date_creation')[:5]
        ctx['titre']               = 'Tableau de Bord'
        return ctx
    
    
    
def a_propos(request):
    """Page À propos de l'hôpital."""
    valeurs = [
        "Excellence médicale",
        "Compassion humaine",
        "Intégrité et transparence",
        "Innovation continue",
        "Accessibilité pour tous"
    ]
    return render(request, "core/a_propos.html", {"titre": "À Propos", "valeurs": valeurs})

def services(request):
    """Page des services médicaux."""
    return render(request, "core/services.html", {"titre": "Nos Services"})


def nos_medecins(request):
    """Page publique de liste des médecins par spécialité."""
    specialite = request.GET.get("specialite", "")
    medecins = Medecin.objects.all().order_by("specialite", "nom")

    if specialite:
        medecins = medecins.filter(specialite=specialite)

    specialites = Medecin.CHOIX_SPECIALITE

    return render(
        request,
        "core/medecins.html",
        {
            "medecins": medecins,
            "specialites": specialites,
            "specialite": specialite,
            "titre": "Nos Médecins",
        },
    )


def contact(request):
    formulaire = FormulaireContact(request.POST or None)

    if request.method == 'POST':
        if formulaire.is_valid():
            formulaire.save()
            messages.success(request, "✅ Votre message a bien été envoyé. Nous vous répondrons sous 24h.")
            return redirect('core:contact')
        else:
            messages.error(request, "⚠️ Veuillez corriger les erreurs.")

    return render(request, 'core/contact.html', {
        'formulaire': formulaire,
        'titre':      'Contactez-nous',
    })