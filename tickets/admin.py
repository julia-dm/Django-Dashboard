from django.contrib import admin

from .models import Ticket


class TicketAdmin(admin.ModelAdmin):
    list_display = ["titre", "statut", "priorite", "cree_le"]
    list_filter = ["statut", "priorite"]
    search_fields = ["titre", "description"]


admin.site.register(Ticket, TicketAdmin)
