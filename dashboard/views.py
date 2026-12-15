import calendar
from datetime import date, timedelta

from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import HabitudeForm, TacheForm
from .models import Habitude, Pointage, Tache

# short names of the days, Monday first
JOURS_COURTS = ["Lu", "Ma", "Me", "Je", "Ve", "Sa", "Di"]


# Hello message that changes with the hour
def salutation(heure):
    if 5 <= heure < 12:
        return "Bonjour"
    if 12 <= heure < 18:
        return "Bon après-midi"
    return "Bonsoir"


# Main page: I prepare all the data here, the template only shows it
@login_required
def accueil(request):
    aujourdhui = timezone.localdate()

    # ---- Habits: the last 7 days ----
    semaine = []
    for i in range(7):
        semaine.append(aujourdhui - timedelta(days=6 - i))  # 6 days ago ... today

    habitudes = []
    for h in Habitude.objects.filter(user=request.user):
        faits = h.jours_faits(semaine[0])  # days where this habit is checked
        jours = []
        for d in semaine:
            jours.append({"date": d, "fait": d in faits, "court": JOURS_COURTS[d.weekday()]})
        habitudes.append({"obj": h, "jours": jours, "serie": h.serie()})

    # ---- Calendar: which month? (the url looks like ?mois=2027-01) ----
    try:
        premier_du_mois = date.fromisoformat(request.GET.get("mois", "") + "-01")
    except ValueError:
        # nothing in the url, or something wrong -> current month
        premier_du_mois = aujourdhui.replace(day=1)

    mois_precedent = premier_du_mois - timedelta(days=1)   # a day in the month before
    mois_suivant = premier_du_mois + timedelta(days=31)    # a day in the month after

    # the day I clicked in the calendar (the url looks like ?jour=2026-12-18)
    try:
        jour_choisi = date.fromisoformat(request.GET.get("jour", ""))
    except ValueError:
        jour_choisi = None

    # the calendar module gives the weeks of the month, 7 dates in each week
    semaines = calendar.Calendar().monthdatescalendar(premier_du_mois.year, premier_du_mois.month)

    # only my tasks that have a deadline in these weeks
    taches_du_mois = Tache.objects.filter(
        user=request.user,
        echeance__gte=semaines[0][0],
        echeance__lte=semaines[-1][-1],
    )

    # the grid for the template: a list of weeks, each week is a list of 7 days
    calendrier = []
    for semaine_du_mois in semaines:
        ligne = []
        for jour in semaine_du_mois:
            taches_du_jour = []
            for t in taches_du_mois:
                if t.echeance == jour:
                    taches_du_jour.append(t)
            ligne.append({
                "date": jour,
                "dans_le_mois": jour.month == premier_du_mois.month,
                "aujourdhui": jour == aujourdhui,
                "taches": taches_du_jour,
            })
        calendrier.append(ligne)

    # the task form: today's date, or the day I clicked
    if jour_choisi:
        tache_form = TacheForm(initial={"echeance": jour_choisi})
    else:
        tache_form = TacheForm(initial={"echeance": aujourdhui})

    contexte = {
        "salutation": salutation(timezone.localtime().hour),
        "aujourdhui": aujourdhui,
        "taches": Tache.objects.filter(user=request.user),
        "tache_form": tache_form,
        "habitudes": habitudes,
        "habitude_form": HabitudeForm(),
        "calendrier": calendrier,
        "mois_affiche": premier_du_mois,
        "mois_precedent": mois_precedent,
        "mois_suivant": mois_suivant,
        "jour_choisi": jour_choisi,
        "jours_courts": JOURS_COURTS,
    }
    return render(request, "dashboard/accueil.html", contexte)


# ---- Tasks ----
# These views only accept POST (a form), then they go back to the dashboard

@login_required
@require_POST
def tache_ajouter(request):
    form = TacheForm(request.POST)
    if form.is_valid():
        tache = form.save(commit=False)  # not saved yet, the user is missing
        tache.user = request.user
        tache.save()
    return redirect("dashboard:accueil")


@login_required
@require_POST
def tache_basculer(request, pk):
    # user=request.user: I can't change the task of someone else
    tache = get_object_or_404(Tache, pk=pk, user=request.user)
    tache.basculer()
    return redirect("dashboard:accueil")


@login_required
@require_POST
def tache_supprimer(request, pk):
    tache = get_object_or_404(Tache, pk=pk, user=request.user)
    tache.delete()
    return redirect("dashboard:accueil")


# ---- Habits ----

@login_required
@require_POST
def habitude_ajouter(request):
    form = HabitudeForm(request.POST)
    if form.is_valid():
        habitude = form.save(commit=False)
        habitude.user = request.user
        habitude.save()
    return redirect("dashboard:accueil")


# Click on a square: check the day, or uncheck it if it was already checked
@login_required
@require_POST
def habitude_pointer(request, pk):
    habitude = get_object_or_404(Habitude, pk=pk, user=request.user)

    try:
        jour = date.fromisoformat(request.POST.get("date", ""))
    except ValueError:
        return HttpResponseBadRequest("Date invalide")

    # only the last 7 days, never the future
    aujourdhui = timezone.localdate()
    if jour > aujourdhui or jour < aujourdhui - timedelta(days=6):
        return HttpResponseBadRequest("Date hors de la semaine")

    deja_coche = Pointage.objects.filter(habitude=habitude, date=jour)
    if deja_coche.exists():
        deja_coche.delete()
    else:
        Pointage.objects.create(habitude=habitude, date=jour)
    return redirect("dashboard:accueil")


@login_required
@require_POST
def habitude_supprimer(request, pk):
    habitude = get_object_or_404(Habitude, pk=pk, user=request.user)
    habitude.delete()
    return redirect("dashboard:accueil")