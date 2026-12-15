from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.accueil, name="accueil"),
    # tasks (pk = the id of the task)
    path("tache/ajouter/", views.tache_ajouter, name="tache_ajouter"),
    path("tache/<int:pk>/basculer/", views.tache_basculer, name="tache_basculer"),
    path("tache/<int:pk>/supprimer/", views.tache_supprimer, name="tache_supprimer"),
    # habits
    path("habitude/ajouter/", views.habitude_ajouter, name="habitude_ajouter"),
    path("habitude/<int:pk>/pointer/", views.habitude_pointer, name="habitude_pointer"),
    path("habitude/<int:pk>/supprimer/", views.habitude_supprimer, name="habitude_supprimer"),
]
