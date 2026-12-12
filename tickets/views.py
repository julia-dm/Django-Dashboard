from django.shortcuts import get_object_or_404, render

from .models import Ticket


def liste(request):
    tickets = Ticket.objects.all()
    return render(request, "tickets/liste.html", {"tickets": tickets})


def detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    return render(request, "tickets/detail.html", {"ticket": ticket})
