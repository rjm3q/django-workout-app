from django.shortcuts import render, redirect
from .forms import WorkoutForm, SetFormSet
from .models import LoggedExercise, Exercise
from .utils import get_muscle_volume_data, get_user_prs  # Import the logic here
import plotly.express as px

def dashboard(request):
    # Fetch the calculated stats
    stats = get_muscle_volume_data(request.user)
    
    if stats is not None:
        # Create a Plotly Chart
        fig = px.bar(
            x=stats.index, 
            y=stats.values, 
            labels={'x': 'Muscle Group', 'y': 'Total Volume (lbs)'},
            title="Volume by Muscle Group"
        )
        chart_html = fig.to_html(full_html=False)
    else:
        chart_html = "<p>No workout data found. Go lift something!</p>"

    user_prs = get_user_prs(request.user)
    return render(request, 'gym/dashboard.html', {
        'chart': chart_html,
        'prs': user_prs
    })

def log_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
        latest_set = Set.objects.filter(logged_exercise__workout__user=request.user).latest('id')
        
        previous_max = Set.objects.filter(
            logged_exercise__exercise=latest_set.logged_exercise.exercise,
            logged_exercise__workout__user=request.user
        ).exclude(id=latest_set.id).aggregate(Max('weight'))['weight__max'] or 0

        if latest_set.weight > previous_max:
            messages.success(request, f"🔥 NEW PR! You just crushed {latest_set.weight} on {latest_set.logged_exercise.exercise.name}!")
            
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
    