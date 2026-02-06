from django import forms
from .models import Workout, LoggedExercise, Set
from django.forms import inlineformset_factory

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['date']
        widgets = {
            'date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
        }

# This creates a group of Set forms linked to a LoggedExercise
SetFormSet = inlineformset_factory(
    LoggedExercise, Set, 
    fields=('weight', 'reps'), 
    extra=1, # Starts with 1 empty row
    can_delete=True
)