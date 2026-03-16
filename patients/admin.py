# ============================================================
# Administration Patient - Baouly's Hospital
# ============================================================
from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class AdminPatient(admin.ModelAdmin):
    list_display         = ('id', 'nom', 'prenom', 'sexe', 'telephone', 'date_creation')
    list_display_links   = ('id', 'nom')
    list_filter          = ('sexe',)
    search_fields        = ('nom', 'prenom', 'telephone')
    ordering             = ('nom', 'prenom')
    list_per_page        = 20
    readonly_fields      = ('date_creation',)
    show_full_result_count = False

    fieldsets = (
        ('Identité', {
            'fields': ('nom', 'prenom', 'sexe'),
        }),
        ('Contact', {
            'fields': ('telephone',),
        }),
        ('Horodatage', {
            'fields': ('date_creation',),
            'classes': ('collapse',),
        }),
    )