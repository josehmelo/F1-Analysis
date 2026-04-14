from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from services.fastf1_service import get_latest_race_data


@login_required
def home(request):
    race_name, drivers, teams, drivers_standings, constructors_standings = get_latest_race_data()

    context = {
        "user": request.user,
        "last_race": race_name,
        "top_drivers": drivers,
        "top_teams": teams,
        "drivers_standings": drivers_standings,
        "constructors_standings": constructors_standings,
    }

    return render(request, 'dashboard.html', context)