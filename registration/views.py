from django.contrib                  import messages
from django.contrib.auth             import login
from django.contrib.auth.mixins      import LoginRequiredMixin
from django.urls                     import reverse_lazy
from django.views.generic            import TemplateView, UpdateView, CreateView

from .forms import FormulaireInscription, FormulaireModifierProfil

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import RedirectView


class RedirectionApresConnexion(LoginRequiredMixin, RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        user = self.request.user

        if user.is_staff or user.is_superuser:
            return reverse_lazy('tableau_de_bord')
        if hasattr(user, 'medecin'):
            return reverse_lazy('medecins:espace_medecin')
        if hasattr(user, 'patient'):
            return reverse_lazy('patients:espace_patient')

        return reverse_lazy('core:accueil')  # fallback
    
class ConfirmerDeconnexion(LoginRequiredMixin, TemplateView):
    template_name = 'registration/confirmer_deconnexion.html'


class Inscription(CreateView):
    form_class    = FormulaireInscription
    template_name = 'registration/inscription.html'
    success_url   = reverse_lazy('core:accueil')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)   # connecte directement après inscription
        messages.success(self.request, f"✅ Bienvenue, {self.object.get_full_name()} !")
        return response

    def form_invalid(self, form):
        messages.error(self.request, "⚠️ Veuillez corriger les erreurs.")
        return super().form_invalid(form)


class ModifierProfil(LoginRequiredMixin, UpdateView):
    form_class    = FormulaireModifierProfil
    template_name = 'registration/modifier_profile.html'
    success_url   = reverse_lazy('registration:profil')

    def get_object(self):
        return self.request.user          # l'utilisateur modifie toujours son propre profil

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "✅ Profil mis à jour.")
        return response


class Profil(LoginRequiredMixin, TemplateView):
    template_name = 'registration/profile.html'