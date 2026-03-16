# ============================================================
# Vues Prescription - Baouly's Hospital  (CBV)
# ============================================================
from django.contrib                  import messages
from django.contrib.auth.mixins      import LoginRequiredMixin
from django.conf                     import settings
from django.db.models                import Q
from django.urls                     import reverse_lazy
from django.views.generic            import (
    ListView, DetailView,
    CreateView, UpdateView, DeleteView,
)

from .models import Prescription
from .forms  import FormulairePrescription


# ──────────────────────────────────────────────
# 1. Liste paginée avec recherche
# ──────────────────────────────────────────────
class ListePrescriptions(LoginRequiredMixin, ListView):
    model               = Prescription
    template_name       = 'prescriptions/liste.html'
    context_object_name = 'page_obj'          # garde le même nom dans le template

    def get_paginate_by(self, queryset):
        return getattr(settings, 'NOMBRE_ELEMENTS_PAR_PAGE', 10)

    def get_queryset(self):
        qs = (
            Prescription.objects
            .select_related('consultation__patient', 'consultation__medecin')
            .all()
        )
        q = self.request.GET.get('q', '')
        if q:
            qs = qs.filter(
                Q(consultation__patient__nom__icontains=q)    |
                Q(consultation__patient__prenom__icontains=q) |
                Q(prescription__icontains=q)
            )
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['recherche'] = self.request.GET.get('q', '')
        ctx['titre']     = 'Prescriptions'
        ctx['total']     = self.get_queryset().count()
        return ctx


# ──────────────────────────────────────────────
# 2. Détail
# ──────────────────────────────────────────────
class DetailPrescription(LoginRequiredMixin, DetailView):
    template_name = 'prescriptions/detail.html'

    def get_queryset(self):
        return Prescription.objects.select_related(
            'consultation__patient',
            'consultation__medecin',
            'consultation__dossier',
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre'] = str(self.object)
        return ctx


# ──────────────────────────────────────────────
# 3. Création
# ──────────────────────────────────────────────
class CreerPrescription(LoginRequiredMixin, CreateView):
    model         = Prescription
    form_class    = FormulairePrescription
    template_name = 'prescriptions/formulaire.html'

    # Pré-remplissage depuis ?consultation_id=…
    def get_initial(self):
        initial = super().get_initial()
        cid = self.request.GET.get('consultation_id')
        if cid:
            initial['consultation'] = cid
        return initial

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"✅ Prescription enregistrée pour "
            f"{self.object.consultation.patient.nom_complet()}."
        )
        return response

    def form_invalid(self, form):
        messages.error(self.request, "⚠️ Veuillez corriger les erreurs.")
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy('prescriptions:detail_prescription', kwargs={'pk': self.object.pk})

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre']  = 'Nouvelle Prescription'
        ctx['action'] = 'Enregistrer'
        return ctx


# ──────────────────────────────────────────────
# 4. Modification
# ──────────────────────────────────────────────
class ModifierPrescription(LoginRequiredMixin, UpdateView):
    model         = Prescription
    form_class    = FormulairePrescription
    template_name = 'prescriptions/formulaire.html'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "✅ Prescription mise à jour.")
        return response

    def get_success_url(self):
        return reverse_lazy('prescriptions:detail_prescription', kwargs={'pk': self.object.pk})

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre']  = 'Modifier la Prescription'
        ctx['action'] = 'Mettre à jour'
        return ctx


# ──────────────────────────────────────────────
# 5. Suppression
# ──────────────────────────────────────────────
class SupprimerPrescription(LoginRequiredMixin, DeleteView):
    model         = Prescription
    template_name = 'prescriptions/confirmer_suppression.html'

    # On mémorise le pk de la consultation AVANT la suppression
    def form_valid(self, form):
        self._consultation_pk = self.object.consultation.pk
        response = super().form_valid(form)
        messages.success(self.request, "🗑️ Prescription supprimée.")
        return response

    def get_success_url(self):
        return reverse_lazy(
            'consultations:detail_consultation',
            kwargs={'pk': self._consultation_pk}
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre'] = 'Supprimer la Prescription'
        return ctx