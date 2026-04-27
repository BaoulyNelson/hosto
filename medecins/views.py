# ============================================================
# Vues Médecin - Baouly's Hospital  (CBV)
# ============================================================
from django.contrib import messages
from django.conf import settings
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView,
)

from .models import Medecin
from .forms import FormulaireMedecin
from core.mixins import StaffRequiredMixin,MedecinRequiredMixin
from django.db.models import Count


# ──────────────────────────────────────────────
# 1. Liste paginée — recherche + filtre spécialité
# ──────────────────────────────────────────────
class ListeMedecins(StaffRequiredMixin, ListView):
    model = Medecin
    template_name = "medecins/liste.html"
    context_object_name = "page_obj"

    def get_paginate_by(self, queryset):
        return getattr(settings, "NOMBRE_ELEMENTS_PAR_PAGE", 10)

    def get_queryset(self):
        qs = Medecin.objects.all()

        if q := self.request.GET.get("q", ""):
            qs = qs.filter(
                Q(nom__icontains=q) | Q(prenom__icontains=q) | Q(email__icontains=q)
            )

        if specialite := self.request.GET.get("specialite", ""):
            qs = qs.filter(specialite=specialite)

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["recherche"] = self.request.GET.get("q", "")
        ctx["specialite"] = self.request.GET.get("specialite", "")
        ctx["specialites"] = Medecin.CHOIX_SPECIALITE
        ctx["titre"] = "Liste des Médecins"
        ctx["total"] = self.get_queryset().count()
        return ctx


# ──────────────────────────────────────────────
# 2. Détail + consultations paginées
# ──────────────────────────────────────────────
class DetailMedecin(StaffRequiredMixin, DetailView):
    model = Medecin
    template_name = "medecins/detail.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        consultations = self.object.consultation_set.select_related("patient").order_by(
            "-date_consultation"
        )
        from django.core.paginator import Paginator

        nb_par_page = getattr(settings, "NOMBRE_ELEMENTS_PAR_PAGE", 10)
        paginateur = Paginator(consultations, nb_par_page)
        ctx["page_obj"] = paginateur.get_page(self.request.GET.get("page", 1))
        ctx["titre"] = str(self.object)
        return ctx


# ──────────────────────────────────────────────
# 3. Création
# ──────────────────────────────────────────────
class CreerMedecin(StaffRequiredMixin, CreateView):
    model = Medecin
    form_class = FormulaireMedecin
    template_name = "medecins/formulaire.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request, f"✅ {self.object.nom_complet()} enregistré avec succès."
        )
        return response

    def form_invalid(self, form):
        messages.error(self.request, "⚠️ Veuillez corriger les erreurs.")
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy("medecins:detail_medecin", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titre"] = "Nouveau Médecin"
        ctx["action"] = "Enregistrer"
        return ctx


# ──────────────────────────────────────────────
# 4. Modification
# ──────────────────────────────────────────────
class ModifierMedecin(StaffRequiredMixin, UpdateView):
    model = Medecin
    form_class = FormulaireMedecin
    template_name = "medecins/formulaire.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f"✅ {self.object.nom_complet()} mis à jour.")
        return response

    def get_success_url(self):
        return reverse_lazy("medecins:detail_medecin", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titre"] = f"Modifier – {self.object.nom_complet()}"
        ctx["action"] = "Mettre à jour"
        return ctx


# ──────────────────────────────────────────────
# 5. Suppression  →  retour à la liste
# ──────────────────────────────────────────────
class SupprimerMedecin(StaffRequiredMixin, DeleteView):
    model = Medecin
    template_name = "medecins/confirmer_suppression.html"
    success_url = reverse_lazy("medecins:liste_medecins")

    def form_valid(self, form):
        nom = self.object.nom_complet()  # capturé avant delete()
        response = super().form_valid(form)
        messages.success(self.request, f"🗑️ {nom} supprimé.")
        return response

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titre"] = f"Supprimer {self.object.nom_complet()}"
        return ctx


# ============================================================
# medecins/views.py  — ajouter ces vues aux existantes
# ============================================================



class EspaceMedecin(MedecinRequiredMixin, TemplateView):
    template_name = 'medecins/espace_medecin.html'

    def get_context_data(self, **kwargs):
        ctx     = super().get_context_data(**kwargs)
        medecin = self.request.user.medecin

        consultations = (
            medecin.consultation_set
            .select_related('patient', 'dossier')
            .order_by('-date_consultation')
        )

        # Patients distincts vus par ce médecin
        nb_patients = (
            consultations.values('patient').distinct().count()
        )

        # 5 dernières consultations
        dernieres = consultations[:5]

        ctx['medecin']         = medecin
        ctx['consultations']   = consultations
        ctx['dernieres']       = dernieres
        ctx['nb_consultations'] = consultations.count()
        ctx['nb_patients']     = nb_patients
        ctx['titre']           = f"Mon Espace – Dr. {medecin.nom_complet()}"
        return ctx


class DetailConsultationMedecin(MedecinRequiredMixin, DetailView):
    """Un médecin ne peut voir que ses propres consultations."""
    template_name = 'medecins/detail_consultation_medecin.html'

    def get_queryset(self):
        from consultations.models import Consultation
        return Consultation.objects.filter(
            medecin=self.request.user.medecin
        ).select_related('patient', 'dossier')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['prescriptions']  = self.object.prescription_set.order_by('-date_prescription')
        ctx['imc']            = self.object.imc()
        ctx['interpretation'] = self.object.interpretation_imc()
        ctx['titre']          = f"Consultation – {self.object.patient.nom_complet()}"
        return ctx