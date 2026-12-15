from django import forms

from .models import Habitude, Tache


# Form to add a task (Django builds it from the Tache model)
class TacheForm(forms.ModelForm):
    class Meta:
        model = Tache
        fields = ["titre", "priorite", "echeance"]
        widgets = {
            "titre": forms.TextInput(attrs={"placeholder": "Nouvelle tâche…"}),
            # type="date" shows a small calendar, and it needs the format 2026-12-14
            "echeance": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }


# Form to add a habit
class HabitudeForm(forms.ModelForm):
    class Meta:
        model = Habitude
        fields = ["icone", "nom", "couleur"]
        widgets = {
            "nom": forms.TextInput(attrs={"placeholder": "Nouvelle habitude…"}),
        }
