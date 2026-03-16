# ============================================================
# Administration Prescription - Baouly's Hospital
# ============================================================
from django.contrib import admin
from .models import Prescription


@admin.register(Prescription)
class AdminPrescription(admin.ModelAdmin):
    list_display         = ('id', 'consultation', 'date_prescription')
    list_display_links   = ('id', 'consultation')
    list_filter          = ('date_prescription',)
    search_fields        = ('consultation__patient__nom', 'consultation__patient__prenom', 'prescription')
    ordering             = ('-date_prescription',)
    list_per_page        = 20
    list_select_related  = ('consultation__patient',)
    date_hierarchy       = 'date_prescription'
    show_full_result_count = False
    autocomplete_fields  = ('consultation',)

    fieldsets = (
        ('Consultation liée', {
            'fields': ('consultation',),
        }),
        ('Contenu', {
            'fields': ('prescription',),
        }),
        ('Horodatage', {
            'fields': ('date_prescription',),
            'classes': ('collapse',),
        }),
    )