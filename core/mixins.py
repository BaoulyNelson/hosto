from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions     import PermissionDenied


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Réserve la vue aux utilisateurs staff. Tout autre utilisateur
    connecté reçoit une 403, un non-connecté est redirigé vers la connexion."""

    def test_func(self):
        return self.request.user.is_staff

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            raise PermissionDenied   # → page 403
        return super().handle_no_permission()  # → redirect login
    
class PatientRequiredMixin(LoginRequiredMixin):
    """Réserve la vue au patient lié au compte connecté."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not hasattr(request.user, 'patient'):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class MedecinRequiredMixin(LoginRequiredMixin):
    """Réserve la vue au médecin lié au compte connecté."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not hasattr(request.user, 'medecin'):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)