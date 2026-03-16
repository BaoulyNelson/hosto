# ============================================================
# Vues Consultation - Baouly's Hospital  (CBV)
# ============================================================
from django.contrib             import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.conf                import settings
from django.db.models           import Q
from django.http                import JsonResponse
from django.urls                import reverse_lazy
from django.views               import View
from django.views.generic       import (
    ListView, DetailView,
    CreateView, UpdateView, DeleteView,
)

from .models  import Consultation
from .forms   import FormulaireConsultation
from dossiers.models import Dossier


# ──────────────────────────────────────────────
# 1. Liste paginée avec recherche
# ──────────────────────────────────────────────
class ListeConsultations(LoginRequiredMixin, ListView):
    model               = Consultation
    template_name       = 'consultations/liste.html'
    context_object_name = 'page_obj'

    def get_paginate_by(self, queryset):
        return getattr(settings, 'NOMBRE_ELEMENTS_PAR_PAGE', 10)

    def get_queryset(self):
        qs = (
            Consultation.objects
            .select_related('patient', 'medecin', 'dossier')
            .all()
        )
        q = self.request.GET.get('q', '')
        if q:
            qs = qs.filter(
                Q(patient__nom__icontains=q)     |
                Q(patient__prenom__icontains=q)  |
                Q(medecin__nom__icontains=q)     |
                Q(diagnostic__icontains=q)
            )
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['recherche'] = self.request.GET.get('q', '')
        ctx['titre']     = 'Consultations'
        ctx['total']     = self.get_queryset().count()
        return ctx


# ──────────────────────────────────────────────
# 2. Détail (+ prescriptions liées, IMC)
# ──────────────────────────────────────────────
class DetailConsultation(LoginRequiredMixin, DetailView):
    template_name = 'consultations/detail.html'

    def get_queryset(self):
        return Consultation.objects.select_related('patient', 'medecin', 'dossier')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['prescriptions']  = (
            self.object.prescription_set.order_by('-date_prescription')
        )
        ctx['imc']            = self.object.imc()
        ctx['interpretation'] = self.object.interpretation_imc()
        ctx['titre']          = str(self.object)
        return ctx


# ──────────────────────────────────────────────
# 3. Création
# ──────────────────────────────────────────────
class CreerConsultation(LoginRequiredMixin, CreateView):
    model         = Consultation
    form_class    = FormulaireConsultation
    template_name = 'consultations/formulaire.html'

    # Pré-remplissage depuis ?patient_id=… et/ou ?dossier_id=…
    def get_initial(self):
        initial = super().get_initial()
        if pid := self.request.GET.get('patient_id'):
            initial['patient'] = pid
        if did := self.request.GET.get('dossier_id'):
            initial['dossier'] = did
        return initial

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"✅ Consultation enregistrée pour "
            f"{self.object.patient.nom_complet()}."
        )
        return response

    def form_invalid(self, form):
        messages.error(self.request, "⚠️ Veuillez corriger les erreurs.")
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy(
            'consultations:detail_consultation',
            kwargs={'pk': self.object.pk}
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre']  = 'Nouvelle Consultation'
        ctx['action'] = 'Enregistrer'
        return ctx


# ──────────────────────────────────────────────
# 4. Modification
# ──────────────────────────────────────────────
class ModifierConsultation(LoginRequiredMixin, UpdateView):
    model         = Consultation
    form_class    = FormulaireConsultation
    template_name = 'consultations/formulaire.html'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "✅ Consultation mise à jour.")
        return response

    def get_success_url(self):
        return reverse_lazy(
            'consultations:detail_consultation',
            kwargs={'pk': self.object.pk}
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre']  = 'Modifier la Consultation'
        ctx['action'] = 'Mettre à jour'
        return ctx


# ──────────────────────────────────────────────
# 5. Suppression
# ──────────────────────────────────────────────
class SupprimerConsultation(LoginRequiredMixin, DeleteView):
    model         = Consultation
    template_name = 'consultations/confirmer_suppression.html'

    def form_valid(self, form):
        self._patient_pk = self.object.patient.pk
        response = super().form_valid(form)
        messages.success(self.request, "🗑️ Consultation supprimée.")
        return response

    def get_success_url(self):
        return reverse_lazy(
            'patients:detail_patient',
            kwargs={'pk': self._patient_pk}
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre'] = 'Supprimer la Consultation'
        return ctx


# ──────────────────────────────────────────────
# 6. API AJAX — dossiers par patient
# ──────────────────────────────────────────────
class DossierParPatient(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        patient_id = request.GET.get('patient_id')
        dossiers   = Dossier.objects.filter(patient_id=patient_id).values('id', 'code')
        return JsonResponse({'dossiers': list(dossiers)})