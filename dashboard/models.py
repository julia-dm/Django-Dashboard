from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone

# Priority of a task: the number is saved, the word is shown
PRIORITES = [
    (1, "Haute"),
    (2, "Normale"),
    (3, "Basse"),
]

# Colors you can choose for a habit
COULEURS = [
    ("#6366f1", "Indigo"),
    ("#10b981", "Vert"),
    ("#f59e0b", "Ambre"),
    ("#ef4444", "Rouge"),
    ("#0ea5e9", "Bleu ciel"),
    ("#ec4899", "Rose"),
]


# A task of my to-do list
class Tache(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    titre = models.CharField(max_length=200)
    priorite = models.PositiveSmallIntegerField(choices=PRIORITES, default=2)
    echeance = models.DateField(null=True, blank=True)  # deadline, not required
    faite = models.BooleanField(default=False)
    creee_le = models.DateTimeField(auto_now_add=True)
    faite_le = models.DateTimeField(null=True, blank=True)

    class Meta:
        # not done first, then by priority, then by deadline
        ordering = ["faite", "priorite", "echeance", "-creee_le"]

    def __str__(self):
        return self.titre

    # click on the checkbox: done <-> not done
    def basculer(self):
        if self.faite:
            self.faite = False
            self.faite_le = None
        else:
            self.faite = True
            self.faite_le = timezone.now()
        self.save()

    # the deadline is passed and the task is still not done
    def en_retard(self):
        if self.faite or self.echeance is None:
            return False
        return self.echeance < timezone.localdate()


# A habit I want to do every day
class Habitude(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    nom = models.CharField(max_length=80)
    icone = models.CharField(max_length=8, default="✨")
    couleur = models.CharField(max_length=7, choices=COULEURS, default="#10b981")
    creee_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["creee_le"]

    def __str__(self):
        return self.nom

    # list of the days where this habit is checked, from "depuis" until today
    def jours_faits(self, depuis):
        jours = []
        for p in Pointage.objects.filter(habitude=self, date__gte=depuis):
            jours.append(p.date)
        return jours

    # streak: how many days in a row the habit is checked
    def serie(self):
        jours = []
        for p in Pointage.objects.filter(habitude=self):
            jours.append(p.date)

        jour = timezone.localdate()
        if jour not in jours:
            # today is not checked yet, so I start from yesterday
            jour = jour - timedelta(days=1)

        n = 0
        while jour in jours:
            n = n + 1
            jour = jour - timedelta(days=1)
        return n


# One check: "this habit was done on this day"
class Pointage(models.Model):
    habitude = models.ForeignKey(Habitude, on_delete=models.CASCADE)
    date = models.DateField()

    class Meta:
        # only one check per habit and per day
        constraints = [
            models.UniqueConstraint(fields=["habitude", "date"], name="un_pointage_par_jour")
        ]

    def __str__(self):
        return f"{self.habitude} - {self.date}"
