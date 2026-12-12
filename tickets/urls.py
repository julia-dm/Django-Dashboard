from django.urls import path

from . import views

app_name = "tickets"

urlpatterns = [
    path("", views.liste, name="liste"),
    path("ticket/<int:pk>/", views.detail, name="detail"),
        path("tableau/", views.tableau, name="tableau"),
        path("nouveau/", views.creer, name="creer"),

]


