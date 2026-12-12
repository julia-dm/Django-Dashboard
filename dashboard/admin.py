from django.contrib import admin

from .models import Habitude, Profil, Tache


class ProfilAdmin(admin.ModelAdmin):
    list_display = ["user", "ville", "couleur"]


class TacheAdmin(admin.ModelAdmin):
    list_display = ["titre", "user", "priorite", "echeance", "faite"]
    list_filter = ["faite", "priorite", "user"]
    search_fields = ["titre"]


class HabitudeAdmin(admin.ModelAdmin):
    list_display = ["icone", "nom", "user"]
    list_filter = ["user"]


admin.site.register(Profil, ProfilAdmin)
admin.site.register(Tache, TacheAdmin)
admin.site.register(Habitude, HabitudeAdmin)