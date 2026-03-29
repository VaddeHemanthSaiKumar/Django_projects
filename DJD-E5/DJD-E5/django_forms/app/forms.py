from django import forms
from .models import ScholarShip

class ScholarShipForm(forms.ModelForm):
    class Meta:
        model = ScholarShip
        fields = "__all__"