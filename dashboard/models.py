from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone

PRIORITES = [
    (1, "Haute"),
    (2, "Normale"),
    (3, "Basse"),
]

COULEURS = [
    ("#6366f1", "Indigo"),
    ("#10b981", "Vert"),
    ("#f59e0b", "Ambre"),
    ("#ef4444", "Rouge"),
    ("#0ea5e9", "Bleu ciel"),
    ("#ec4899", "Rose"),
]

class Profil(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profil"
    )
    ville = models.CharField(max_length=80, default="Bruxelles")
    couleur = models.CharField(max_length=7, choices=COULEURS, default="#6366f1")

    def __str__(self):
        return f"Profil de {self.user}"

class Tache(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="taches"
    )
    titre = models.CharField(max_length=200)
    priorite = models.PositiveSmallIntegerField(choices=PRIORITES, default=2)
    echeance = models.DateField(null=True, blank=True)
    faite = models.BooleanField(default=False)
    creee_le = models.DateTimeField(auto_now_add=True)
    faite_le = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["faite", "priorite", "echeance", "-creee_le"]

    def __str__(self):
        return self.titre

    def basculer(self):
        self.faite = not self.faite
        self.faite_le = timezone.now() if self.faite else None
        self.save(update_fields=["faite", "faite_le"])

    @property
    def en_retard(self):
        return (
            not self.faite
            and self.echeance is not None
            and self.echeance < timezone.localdate()
        )
class Habitude(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="habitudes"
    )
    nom = models.CharField(max_length=80)
    icone = models.CharField(max_length=8, default="✨")
    couleur = models.CharField(max_length=7, choices=COULEURS, default="#10b981")
    creee_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["creee_le"]

    def __str__(self):
        return self.nom
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="habitudes"
    )
    nom = models.CharField(max_length=80)
    icone = models.CharField(max_length=8, default="✨")
    couleur = models.CharField(max_length=7, choices=COULEURS, default="#10b981")
    creee_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["creee_le"]

    def __str__(self):
        return self.nom

    def jours_faits(self, depuis):
        return set(
            self.pointages.filter(date__gte=depuis).values_list("date", flat=True)
        )

    def serie(self):
        jour = timezone.localdate()
        dates = set(self.pointages.values_list("date", flat=True))
        if jour not in dates:
            jour -= timedelta(days=1)
        n = 0
        while jour in dates:
            n += 1
            jour -= timedelta(days=1)
        return n