from django.shortcuts import render

# Home do site

def home(request):
    return render(request, 'home.html')
