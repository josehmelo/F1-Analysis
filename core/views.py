from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Home do site
@login_required #garante que o usuario esteja logado para acessar a home
def home(request):
    context = {
        "user": request.user, #passa o usuario logado para o template
        "last_race": "GP de Mônaco",
        "top_drivers": [{"name": "Lewis Hamilton", "team": "Ferrari"}, {"name": "Charles Leclerc", "team": "Ferrari"}, {"name": "Lando Norris", "team": "Mclaren"},],
        
        "top_teams": [{"name": "Ferrari", "points": 105},{"name": "McLaren", "points": 95},]
        
    }
    return render(request, 'dashboard.html', context)