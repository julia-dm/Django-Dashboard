import calendar
from datetime import date, timedelta

from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import HabitudeForm, TacheForm
from .models import Habitude, Pointage, Profil, Tache



JOURS_COURTS = ["Lu", "Ma", "Me", "Je", "Ve", "Sa", "Di"]


def salutation(heure):
    if 5 <= heure < 12:
        return "Bonjour"
    if 12 <= heure < 18:
        return "Bon après-midi"
    return "Bonsoir"


@login_required
def accueil(request):
    profil, cree = Profil.objects.get_or_create(user=request.user)
    aujourdhui = timezone.localdate()

    # Les 7 derniers jours, du plus ancien à aujourd'hui
    semaine = []
    for i in range(6, -1, -1):
        semaine.append(aujourdhui - timedelta(days=i))

    # Pour chaque habitude : quels jours sont cochés + la série
    habitudes = []
    for h in Habitude.objects.filter(user=request.user):
        faits = h.jours_faits(semaine[0])
        jours = []
        for d in semaine:
            jours.append({"date": d, "fait": d in faits, "court": JOURS_COURTS[d.weekday()]})
        habitudes.append({"obj": h, "jours": jours, "serie": h.serie()})
    # --- Calendrier du mois ---
    annee = aujourdhui.year
    mois = aujourdhui.month
    semaines_dates = calendar.Calendar(firstweekday=0).monthdatescalendar(annee, mois)

    # 1) Ranger les tâches par jour : {date: [tâche, tâche, ...]}
    premier_jour = semaines_dates[0][0]
    dernier_jour = semaines_dates[-1][-1]
    taches_du_mois = Tache.objects.filter(
        user=request.user, echeance__range=(premier_jour, dernier_jour)
    )
    taches_par_jour = {}
    for t in taches_du_mois:
        if t.echeance not in taches_par_jour:
            taches_par_jour[t.echeance] = []
        taches_par_jour[t.echeance].append(t)

    # 2) Construire la grille pour le template
    calendrier = []
    for semaine in semaines_dates:
        ligne = []
        for jour in semaine:
            ligne.append({
                "date": jour,
                "dans_le_mois": jour.month == mois,
                "aujourdhui": jour == aujourdhui,
                "taches": taches_par_jour.get(jour, []),
            })
        calendrier.append(ligne)
    contexte = {
        "profil": profil,
        "salutation": salutation(timezone.localtime().hour),
        "aujourdhui": aujourdhui,
        "taches": Tache.objects.filter(user=request.user),
        "tache_form": TacheForm(),
        "habitudes": habitudes,
        "semaine": semaine,
        "habitude_form": HabitudeForm(),
        "calendrier": calendrier,
        "mois_affiche": date(annee, mois, 1),
    }
    return render(request, "dashboard/accueil.html", contexte)




# --- Tâches ---------------------------------------------------------------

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


# --- Habitudes ------------------------------------------------------------

@login_required
@require_POST
def habitude_ajouter(request):
    form = HabitudeForm(request.POST)
    if form.is_valid():
        habitude = form.save(commit=False)
        habitude.user = request.user
        habitude.save()
    return redirect("dashboard:accueil")


@login_required
@require_POST
def habitude_pointer(request, pk):
    habitude = get_object_or_404(Habitude, pk=pk, user=request.user)
    try:
        jour = date.fromisoformat(request.POST.get("date", ""))
    except ValueError:
        return HttpResponseBadRequest("Date invalide")

    aujourdhui = timezone.localdate()
    if not (aujourdhui - timedelta(days=6) <= jour <= aujourdhui):
        return HttpResponseBadRequest("Date hors de la semaine")

    pointage, cree = Pointage.objects.get_or_create(habitude=habitude, date=jour)
    if not cree:
        pointage.delete()
    return redirect("dashboard:accueil")


@login_required
@require_POST
def habitude_supprimer(request, pk):
    habitude = get_object_or_404(Habitude, pk=pk, user=request.user)
    habitude.delete()
    return redirect("dashboard:accueil")