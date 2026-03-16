# ============================================================
# Administration Consultation - Baouly's Hospital
# ============================================================
from django.contrib import admin
from .models import Consultation


@admin.register(Consultation)
class AdminConsultation(admin.ModelAdmin):
    list_display         = ('id', 'patient', 'medecin', 'dossier', 'poids', 'hauteur', 'date_consultation')
    list_display_links   = ('id', 'patient')
    list_filter          = ('date_consultation', 'medecin__specialite')
    search_fields        = ('patient__nom', 'patient__prenom', 'medecin__nom', 'diagnostic')
    ordering             = ('-date_consultation',)
    list_per_page        = 20
    list_select_related  = ('patient', 'medecin', 'dossier')
    date_hierarchy       = 'date_consultation'
    show_full_result_count = False
    autocomplete_fields  = ('patient', 'medecin', 'dossier')

    fieldsets = (
        ('Participants', {
            'fields': ('patient', 'medecin', 'dossier'),
        }),
        ('Données cliniques', {
            'fields': ('poids', 'hauteur', 'diagnostic'),
        }),
        ('Horodatage', {
            'fields': ('date_consultation',),
            'classes': ('collapse',),
        }),
    )