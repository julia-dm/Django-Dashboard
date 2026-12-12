from django.contrib import admin

from .models import Habitude, Profil, Tache


@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display = ["user", "ville", "couleur"]


@admin.register(Tache)
class TacheAdmin(admin.ModelAdmin):
    list_display = ["titre", "user", "priorite", "echeance", "faite"]
    list_filter = ["faite", "priorite", "user"]
    search_fields = ["titre"]


@admin.register(Habitude)
class HabitudeAdmin(admin.ModelAdmin):
    list_display = ["icone", "nom", "user"]
    list_filter = ["user"]