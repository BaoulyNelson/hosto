from django.contrib import admin
from .models import Contact


@admin.register(Contact)
class AdminContact(admin.ModelAdmin):
    list_display   = ('nom', 'telephone', 'email', 'type_demande', 'lu', 'date_envoi')
    list_filter    = ('lu', 'type_demande', 'date_envoi')
    search_fields  = ('nom', 'telephone', 'email', 'message')
    ordering       = ('-date_envoi',)
    readonly_fields = ('nom', 'telephone', 'email', 'type_demande', 'message', 'date_envoi')
    list_editable  = ('lu',)