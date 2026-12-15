from django.contrib import admin

from .models import Habitude, Tache


# My tables in the admin page /admin/
class TacheAdmin(admin.ModelAdmin):
    list_display = ["titre", "user", "priorite", "echeance", "faite"]


class HabitudeAdmin(admin.ModelAdmin):
    list_display = ["icone", "nom", "user"]


admin.site.register(Tache, TacheAdmin)
admin.site.register(Habitude, HabitudeAdmin)
