from django.db import models

STATUTS = [
    ("a_faire", "À faire"),
    ("en_cours", "En cours"),
    ("fait", "Fait"),
]

PRIORITES = [
    (1, "Haute"),
    (2, "Normale"),
    (3, "Basse"),
]


class Ticket(models.Model):
    titre = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    statut = models.CharField(max_length=10, choices=STATUTS, default="a_faire")
    priorite = models.PositiveSmallIntegerField(choices=PRIORITES, default=2)
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["priorite", "-cree_le"]

    def __str__(self):
        return self.titre
