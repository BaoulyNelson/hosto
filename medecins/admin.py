# ============================================================
# Administration Médecin - Baouly's Hospital
# ============================================================
from django.contrib import admin
from .models import Medecin


@admin.register(Medecin)
class AdminMedecin(admin.ModelAdmin):
    list_display         = ('id', 'nom', 'prenom', 'sexe', 'specialite', 'telephone', 'email')
    list_display_links   = ('id', 'nom')
    list_filter          = ('sexe', 'specialite')
    search_fields        = ('nom', 'prenom', 'email', 'telephone')
    ordering             = ('specialite', 'nom')
    list_per_page        = 20
    readonly_fields      = ('date_creation',)
    show_full_result_count = False

    fieldsets = (
        ('Identité', {
            'fields': ('nom', 'prenom', 'sexe'),
        }),
        ('Profil médical', {
            'fields': ('specialite',),
        }),
        ('Contact', {
            'fields': ('telephone', 'email'),
        }),
        ('Horodatage', {
            'fields': ('date_creation',),
            'classes': ('collapse',),
        }),
    )