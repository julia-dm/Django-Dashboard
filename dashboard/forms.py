from django import forms

from .models import Habitude, Tache


class TacheForm(forms.ModelForm):
    class Meta:
        model = Tache
        fields = ["titre", "priorite", "echeance"]
        widgets = {
            "titre": forms.TextInput(attrs={"placeholder": "Nouvelle tâche…", "autocomplete": "off"}),
                       "echeance": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }


class HabitudeForm(forms.ModelForm):
    class Meta:
        model = Habitude
        fields = ["icone", "nom", "couleur"]
        widgets = {
            "icone": forms.TextInput(attrs={"maxlength": 8}),
            "nom": forms.TextInput(attrs={"placeholder": "Nouvelle habitude…", "autocomplete": "off"}),
        }