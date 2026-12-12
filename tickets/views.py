from django.http import HttpResponse


def accueil(request):
    return HttpResponse("Bonjour, Django !")

def a_propos(request):
    return HttpResponse("Application de tickets, TP CF2M")
