from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from .models import Profil


def salutation(heure):
    if 5 <= heure < 12:
        return "Bonjour"
    if 12 <= heure < 18:
        return "Bon après-midi"
    return "Bonsoir"


@login_required
def accueil(request):
    profil, cree = Profil.objects.get_or_create(user=request.user)
    contexte = {
        "profil": profil,
        "salutation": salutation(timezone.localtime().hour),
        "aujourdhui": timezone.localdate(),
    }
    return render(request, "dashboard/accueil.html", contexte)