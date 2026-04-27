# ============================================================
# Vues Patient - Baouly's Hospital  (CBV)
# ============================================================
from django.contrib import messages
from django.conf import settings
from django.db.models import Q
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView,
)

from .models import Patient
from .forms import FormulairePatient
from django.urls import reverse_lazy
from core.mixins import StaffRequiredMixin,PatientRequiredMixin


# ──────────────────────────────────────────────
# 1. Liste paginée avec recherche
# ──────────────────────────────────────────────
class ListePatients(StaffRequiredMixin, ListView):
    model = Patient
    template_name = "patients/liste.html"
    context_object_name = "page_obj"

    def get_paginate_by(self, queryset):
        return getattr(settings, "NOMBRE_ELEMENTS_PAR_PAGE", 10)

    def get_queryset(self):
        qs = Patient.objects.all()
        if q := self.request.GET.get("q", ""):
            qs = qs.filter(
                Q(nom__icontains=q) | Q(prenom__icontains=q) | Q(telephone__icontains=q)
            )
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["recherche"] = self.request.GET.get("q", "")
        ctx["titre"] = "Liste des Patients"
        ctx["total"] = self.get_queryset().count()
        return ctx


# ──────────────────────────────────────────────
# 2. Détail — consultations + dossiers liés
# ──────────────────────────────────────────────
class DetailPatient(StaffRequiredMixin, DetailView):
    model = Patient
    template_name = "patients/detail.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["consultations"] = self.object.consultation_set.select_related(
            "medecin", "dossier"
        ).order_by("-date_consultation")
        ctx["dossiers"] = self.object.dossier_set.all()
        ctx["titre"] = f"Dossier de {self.object.nom_complet()}"
        return ctx


# ──────────────────────────────────────────────
# 3. Création
# ──────────────────────────────────────────────
class CreerPatient(StaffRequiredMixin, CreateView):
    model = Patient
    form_class = FormulairePatient
    template_name = "patients/formulaire.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"✅ Patient {self.object.nom_complet()} enregistré avec succès.",
        )
        return response

    def form_invalid(self, form):
        messages.error(self.request, "⚠️ Veuillez corriger les erreurs ci-dessous.")
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy("patients:detail_patient", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titre"] = "Nouveau Patient"
        ctx["action"] = "Enregistrer"
        return ctx


# ──────────────────────────────────────────────
# 4. Modification
# ──────────────────────────────────────────────
class ModifierPatient(StaffRequiredMixin, UpdateView):
    model = Patient
    form_class = FormulairePatient
    template_name = "patients/formulaire.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request, f"✅ Patient {self.object.nom_complet()} mis à jour."
        )
        return response

    def form_invalid(self, form):
        messages.error(self.request, "⚠️ Veuillez corriger les erreurs ci-dessous.")
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy("patients:detail_patient", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titre"] = f"Modifier – {self.object.nom_complet()}"
        ctx["action"] = "Mettre à jour"
        return ctx


# ──────────────────────────────────────────────
# 5. Suppression  →  retour à la liste
# ──────────────────────────────────────────────
class SupprimerPatient(StaffRequiredMixin, DeleteView):
    model = Patient
    template_name = "patients/confirmer_suppression.html"
    success_url = reverse_lazy("patients:liste_patients")

    def form_valid(self, form):
        nom = self.object.nom_complet()  # capturé avant delete()
        response = super().form_valid(form)
        messages.success(self.request, f"🗑️ Patient {nom} supprimé.")
        return response

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titre"] = f"Supprimer {self.object.nom_complet()}"
        return ctx



# ============================================================
# patients/views.py  — ajouter ces vues aux existantes
# ============================================================


class EspacePatient(PatientRequiredMixin, TemplateView):
    template_name = 'patients/espace_patient.html'

    def get_context_data(self, **kwargs):
        ctx     = super().get_context_data(**kwargs)
        patient = self.request.user.patient

        consultations = (
            patient.consultation_set
            .select_related('medecin', 'dossier')
            .order_by('-date_consultation')
        )

        ctx['patient']       = patient
        ctx['consultations'] = consultations
        ctx['dossiers']      = patient.dossier_set.all()
        ctx['nb_consultations'] = consultations.count()
        ctx['titre']         = f"Mon Espace – {patient.nom_complet()}"
        return ctx


class DetailConsultationPatient(PatientRequiredMixin, DetailView):
    """Un patient ne peut voir que ses propres consultations."""
    template_name = 'patients/detail_consultation_patient.html'

    def get_queryset(self):
        from consultations.models import Consultation
        return Consultation.objects.filter(
            patient=self.request.user.patient
        ).select_related('medecin', 'dossier')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['prescriptions'] = self.object.prescription_set.order_by('-date_prescription')
        ctx['imc']           = self.object.imc()
        ctx['interpretation'] = self.object.interpretation_imc()
        ctx['titre']         = f"Consultation du {self.object.date_consultation:%d/%m/%Y}"
        return ctx