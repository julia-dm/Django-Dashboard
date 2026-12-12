from django.test import TestCase
from django.urls import reverse

from .models import Ticket


class ListeTests(TestCase):
    def test_la_liste_affiche_les_tickets(self):
        Ticket.objects.create(titre="Corriger le bug du menu")
        reponse = self.client.get(reverse("tickets:liste"))
        self.assertEqual(reponse.status_code, 200)
        self.assertContains(reponse, "Corriger le bug du menu")

    def test_un_ticket_inconnu_donne_404(self):
        reponse = self.client.get(reverse("tickets:detail", args=[999]))
        self.assertEqual(reponse.status_code, 404)
