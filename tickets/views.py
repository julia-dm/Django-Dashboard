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


from django.shortcuts import get_object_or_404, redirect, render

from .forms import TicketForm


def creer(request):
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save()
            return redirect("tickets:detail", pk=ticket.pk)
    else:
        form = TicketForm()
    return render(request, "tickets/creer.html", {"form": form})
