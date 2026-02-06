import pandas as pd
from django.db.models import Max
from .models import Set, LoggedExercise

def get_muscle_volume_data(user):
    # 1. Pull raw data from Postgres via the Django ORM
    data = Set.objects.filter(logged_exercise__workout__user=user).values(
        'logged_exercise__workout__date',
        'logged_exercise__exercise__muscle_group',
        'weight', 'reps'
    )
    
    # 2. Load into a Pandas DataFrame
    if not data:
        return None
        
    df = pd.DataFrame(list(data))
    
    # 3. Perform the calculation: Volume = Weight * Reps
    df['volume'] = df['weight'] * df['reps']
    
    # 4. Group by Muscle Group and sum the volume
    # This turns raw sets into: {"Chest": 5000, "Legs": 8500, ...}
    stats = df.groupby('logged_exercise__exercise__muscle_group')['volume'].sum()
    
    return stats


def get_user_prs(user):
    # Returns the max weight for every exercise the user has done
    prs = Set.objects.filter(logged_exercise__workout__user=user) \
        .values('logged_exercise__exercise__name') \
        .annotate(max_weight=Max('weight')) \
        .order_by('-max_weight')
    return prs