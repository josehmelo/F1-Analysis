from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from services.fastf1_service import get_race_data

# Home do site
@login_required #garante que o usuario esteja logado para acessar a home
def home(request):
    
    race_name, drivers, teams = get_race_data() #chama a função para obter os resultados da última corrida
    
    context = {
        "user": request.user,
        "last_race": race_name,
        "top_drivers": drivers,
        "top_teams": teams,
        
        
    }
    return render(request, 'dashboard.html', context) #renderiza o template dashboard.html passando o contexto com os resultados da última corrida