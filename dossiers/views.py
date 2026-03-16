# ============================================================
# Vues Dossier Médical - Baouly's Hospital  (CBV)
# ============================================================
from django.contrib             import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.conf                import settings
from django.db.models           import Q
from django.shortcuts import render
from django.urls                import reverse_lazy
from django.views               import View
from django.views.generic       import (
    ListView, DetailView,
    CreateView, UpdateView, DeleteView,
)

from .models import Dossier
from .forms  import FormulaireDossier


# ──────────────────────────────────────────────
# 1. Liste paginée avec recherche
# ──────────────────────────────────────────────
class ListeDossiers(LoginRequiredMixin, ListView):
    model               = Dossier
    template_name       = 'dossiers/liste.html'
    context_object_name = 'page_obj'

    def get_paginate_by(self, queryset):
        return getattr(settings, 'NOMBRE_ELEMENTS_PAR_PAGE', 10)

    def get_queryset(self):
        qs = Dossier.objects.select_related('patient').all()
        q  = self.request.GET.get('q', '')
        if q:
            qs = qs.filter(
                Q(code__icontains=q)            |
                Q(patient__nom__icontains=q)    |
                Q(patient__prenom__icontains=q)
            )
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['recherche'] = self.request.GET.get('q', '')
        ctx['titre']     = 'Dossiers Médicaux'
        ctx['total']     = self.get_queryset().count()
        return ctx


# ──────────────────────────────────────────────
# 2. Détail + consultations paginées
# ──────────────────────────────────────────────
class DetailDossier(LoginRequiredMixin, DetailView):
    template_name = 'dossiers/detail.html'

    def get_queryset(self):
        return Dossier.objects.select_related('patient')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        # Pagination des consultations liées, réalisée manuellement
        # car ListView ne gère qu'un seul queryset principal.
        consultations = (
            self.object.consultation_set
            .select_related('medecin')
            .order_by('-date_consultation')
        )
        from django.core.paginator import Paginator
        nb_par_page = getattr(settings, 'NOMBRE_ELEMENTS_PAR_PAGE', 10)
        paginateur  = Paginator(consultations, nb_par_page)
        ctx['page_obj'] = paginateur.get_page(self.request.GET.get('page', 1))
        ctx['titre']    = str(self.object)
        return ctx


# ──────────────────────────────────────────────
# 3. Création
# ──────────────────────────────────────────────
class CreerDossier(LoginRequiredMixin, CreateView):
    model         = Dossier
    form_class    = FormulaireDossier
    template_name = 'dossiers/formulaire.html'

    def get_initial(self):
        initial = super().get_initial()
        if pid := self.request.GET.get('patient_id'):
            initial['patient'] = pid
        return initial

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"✅ Dossier {self.object.code} créé pour "
            f"{self.object.patient.nom_complet()}."
        )
        return response

    def form_invalid(self, form):
        messages.error(self.request, "⚠️ Veuillez corriger les erreurs.")
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy('dossiers:detail_dossier', kwargs={'pk': self.object.pk})

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre']  = 'Nouveau Dossier Médical'
        ctx['action'] = 'Créer le dossier'
        return ctx


# ──────────────────────────────────────────────
# 4. Modification
# ──────────────────────────────────────────────
class ModifierDossier(LoginRequiredMixin, UpdateView):
    model         = Dossier
    form_class    = FormulaireDossier
    template_name = 'dossiers/formulaire.html'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f"✅ Dossier {self.object.code} mis à jour.")
        return response

    def get_success_url(self):
        return reverse_lazy('dossiers:detail_dossier', kwargs={'pk': self.object.pk})

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre']  = f'Modifier – {self.object.code}'
        ctx['action'] = 'Mettre à jour'
        return ctx


# ──────────────────────────────────────────────
# 5. Suppression  →  retour à la liste
# ──────────────────────────────────────────────
class SupprimerDossier(LoginRequiredMixin, DeleteView):
    model         = Dossier
    template_name = 'dossiers/confirmer_suppression.html'
    success_url   = reverse_lazy('dossiers:liste_dossiers')  # destination fixe

    def form_valid(self, form):
        code = self.object.code          # on capture avant la suppression
        response = super().form_valid(form)
        messages.success(self.request, f"🗑️ Dossier {code} supprimé.")
        return response

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titre'] = f'Supprimer le dossier {self.object.code}'
        return ctx


# ──────────────────────────────────────────────
# 6. Recherche dédiée (page séparée)
# ──────────────────────────────────────────────
class RechercherDossierPatient(LoginRequiredMixin, View):
    template_name = 'dossiers/recherche.html'

    def get(self, request, *args, **kwargs):
        q        = request.GET.get('q', '')
        resultats = []
        if q:
            resultats = (
                Dossier.objects
                .select_related('patient')
                .filter(
                    Q(code__icontains=q)            |
                    Q(patient__nom__icontains=q)    |
                    Q(patient__prenom__icontains=q)
                )
            )
        return render(request, self.template_name, {
            'resultats': resultats,
            'recherche': q,
            'titre':     'Rechercher un Dossier',
        })