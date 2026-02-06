from django.shortcuts import render, redirect
from .forms import WorkoutForm, SetFormSet
from .models import LoggedExercise, Exercise

def log_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
            
            # Note: In a production app, you'd loop through exercises.
            # For this MVP, we'll assume logging one exercise with multiple sets.
            # You can expand this logic to handle a list of exercises later.
            return redirect('dashboard')
    else:
        form = WorkoutForm()
        # We'll pass an exercise to the template to log against
        exercises = Exercise.objects.all()
        set_formset = SetFormSet()
        
    return render(request, 'gym/log_workout.html', {
        'form': form,
        'set_formset': set_formset,
        'exercises': exercises
    })
    