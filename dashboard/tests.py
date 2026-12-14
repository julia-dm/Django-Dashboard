from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Habitude, Tache


class DashboardTests(TestCase):
    # runs before each test: 2 users, and I'm logged in as "yuliia"
    def setUp(self):
        self.moi = User.objects.create_user("yuliia", password="motdepasse-123")
        self.autre = User.objects.create_user("bob", password="motdepasse-123")
        self.client.login(username="yuliia", password="motdepasse-123")

    # not logged in -> sent to the login page
    def test_page_fermee_sans_connexion(self):
        self.client.logout()
        r = self.client.get(reverse("dashboard:accueil"))
        self.assertEqual(r.status_code, 302)
        self.assertIn(reverse("login"), r.url)

    # a new task is saved with my user
    def test_ajouter_tache(self):
        self.client.post(reverse("dashboard:tache_ajouter"), {"titre": "Finir le rapport", "priorite": 1})
        t = Tache.objects.get(titre="Finir le rapport")
        self.assertEqual(t.user, self.moi)

    # I can't delete the task of another user
    def test_je_ne_peux_pas_supprimer_la_tache_dun_autre(self):
        t = Tache.objects.create(user=self.autre, titre="Bob")
        r = self.client.post(reverse("dashboard:tache_supprimer", args=[t.pk]))
        self.assertEqual(r.status_code, 404)
        self.assertTrue(Tache.objects.filter(pk=t.pk).exists())

    # one click checks today, a second click unchecks it
    def test_cocher_puis_decocher_habitude(self):
        h = Habitude.objects.create(user=self.moi, nom="Eau")
        url = reverse("dashboard:habitude_pointer", args=[h.pk])
        aujourdhui = timezone.localdate().isoformat()
        self.client.post(url, {"date": aujourdhui})
        self.assertEqual(h.serie(), 1)
        self.client.post(url, {"date": aujourdhui})
        self.assertEqual(h.serie(), 0)

    # I can't check a habit in the future
    def test_habitude_date_future_refusee(self):
        h = Habitude.objects.create(user=self.moi, nom="Sport")
        demain = timezone.localdate() + timedelta(days=1)
        r = self.client.post(reverse("dashboard:habitude_pointer", args=[h.pk]), {"date": demain.isoformat()})
        self.assertEqual(r.status_code, 400)