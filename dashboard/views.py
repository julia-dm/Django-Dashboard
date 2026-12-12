from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import TacheForm
from .models import Profil, Tache


def salutation(heure):
    if 5 <= heure < 12:
        return "Bonjour"
    if 12 <= heure < 18:
        return "Bon après-midi"
    return "Bonsoir"


@login_required
def accueil(request):
    profil, cree = Profil.objects.get_or_create(user=request.user)
    taches = Tache.objects.filter(user=request.user)
    contexte = {
        "profil": profil,
        "salutation": salutation(timezone.localtime().hour),
        "aujourdhui": timezone.localdate(),
        "taches": taches,
        "tache_form": TacheForm(),
    }
    return render(request, "dashboard/accueil.html", contexte)


@login_required
@require_POST
def tache_ajouter(request):
    form = TacheForm(request.POST)
    if form.is_valid():
        tache = form.save(commit=False)
        tache.user = request.user
        tache.save()
    return redirect("dashboard:accueil")


@login_required
@require_POST
def tache_basculer(request, pk):
    tache = get_object_or_404(Tache, pk=pk, user=request.user)
    tache.basculer()
    return redirect("dashboard:accueil")


@login_required
@require_POST
def tache_supprimer(request, pk):
    tache = get_object_or_404(Tache, pk=pk, user=request.user)
    tache.delete()
    return redirect("dashboard:accueil")