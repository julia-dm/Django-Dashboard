from django import forms

from .models import Tache


class TacheForm(forms.ModelForm):
    class Meta:
        model = Tache
        fields = ["titre", "priorite", "echeance"]
        widgets = {
            "titre": forms.TextInput(attrs={"placeholder": "Nouvelle tâche…", "autocomplete": "off"}),
            "echeance": forms.DateInput(attrs={"type": "date"}),
        }