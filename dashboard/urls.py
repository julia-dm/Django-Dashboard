from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("tache/ajouter/", views.tache_ajouter, name="tache_ajouter"),
    path("tache/<int:pk>/basculer/", views.tache_basculer, name="tache_basculer"),
    path("tache/<int:pk>/supprimer/", views.tache_supprimer, name="tache_supprimer"),
]