from django.shortcuts import render
from employer.models.vacancy import Vacancy
import logging
from .forms import VacancyForm

logger = logging.getLogger(__name__)
# Create your views here.

async def employer_home(request):
    return render(request, 'home.html')

def add_vacancy(request):
    if request.method == 'GET':
        vacancies = Vacancy.objects.all()
        return render(request, 'add_vacancy.html', {'form': VacancyForm(), 'vacancies': vacancies})
    if request.method == 'POST':
        form = VacancyForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data['title']
            description = form.cleaned_data['description']
            context = form.cleaned_data['context']
            # Сохраняем в бд
            try:
                res = Vacancy.objects.create(
                    title=title,
                    description=description,
                    context=context,
                )
                logger.info(f"создана вакансия: {res.title}")
            except Exception as e:
                logger.error(f"Error saving vacancy: {e}")
            return render(request, 'home.html')
