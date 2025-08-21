from django.shortcuts import render
from .models import Resume

# Create your views here.
 
def worker_home(request):
    return render(request, 'home.html', {'title': 'Worker Dashboard'}) 