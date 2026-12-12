from django.shortcuts import get_object_or_404, render

from .models import STATUTS, Ticket


def liste(request):
    tickets = Ticket.objects.all()
    return render(request, "tickets/liste.html", {"tickets": tickets})


def detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    return render(request, "tickets/detail.html", {"ticket": ticket})



def tableau(request):
    colonnes = []
    for code, libelle in STATUTS:
        colonnes.append({
            "libelle": libelle,
            "tickets": Ticket.objects.filter(statut=code),
        })
    return render(request, "tickets/tableau.html", {"colonnes": colonnes})
