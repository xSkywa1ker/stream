from django.shortcuts import render

# Create your views here.

def employer_home(request):
    return render(request, 'home.html', {'title': 'Employer Dashboard'})