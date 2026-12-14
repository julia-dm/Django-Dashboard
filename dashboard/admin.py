from django.contrib import admin

from .models import Habitude, Tache

class TacheAdmin(admin.ModelAdmin):
    list_display = ["titre", "user", "priorite", "echeance", "faite"]
    list_filter = ["faite", "priorite", "user"]
    search_fields = ["titre"]


class HabitudeAdmin(admin.ModelAdmin):
    list_display = ["icone", "nom", "user"]
    list_filter = ["user"]


admin.site.register(Tache, TacheAdmin)
admin.site.register(Habitude, HabitudeAdmin)