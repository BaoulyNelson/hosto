# ============================================================
# Administration Dossier - Baouly's Hospital
# ============================================================
from django.contrib import admin
from .models import Dossier


@admin.register(Dossier)
class AdminDossier(admin.ModelAdmin):
    list_display         = ('id', 'code', 'patient', 'date_enregistrement', 'nombre_consultations')
    list_display_links   = ('id', 'code')
    list_filter          = ('date_enregistrement',)
    search_fields        = ('code', 'patient__nom', 'patient__prenom')
    ordering             = ('-date_enregistrement',)
    list_per_page        = 20
    list_select_related  = ('patient',)
    readonly_fields      = ('code', 'date_enregistrement')
    show_full_result_count = False
    autocomplete_fields  = ('patient',)

    @admin.display(description='Consultations')
    def nombre_consultations(self, obj):
        return obj.consultation_set.count()

    fieldsets = (
        ('Identification', {
            'fields': ('code', 'patient'),
        }),
        ('Informations', {
            'fields': ('notes',),
        }),
        ('Horodatage', {
            'fields': ('date_enregistrement',),
            'classes': ('collapse',),
        }),
    )