from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from employer.models.vacancy import Vacancy
import logging
from .forms import VacancyForm, RegisterForm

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
        
def login_view(request):
    # if request.user.is_authenticated:   # Если пользователь уже авторизован, перенаправляем в зависимости от роли
    #     if request.user.role == 'worker':
    #         return redirect('worker:home')        # используем пространство имен worker
    #     elif request.user.role == 'employer':
    #         return redirect('employer:home')      # используем пространство имен employer

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)   # Стандартная форма, принимающая и проверяющая валидность username и password
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)  # Проверяем, существует ли пользователь с такими данными (return User or None)
            if user is not None:
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')
                #logger.info(f"Пользователь {username} вошел в систему с ролью {user.role}")
                # Перенаправление в зависимости от роли
                return redirect('employer:home')
            else:
                messages.error(request, "Неверное имя пользователя или пароль.")
        else:
            messages.error(request, "Пожалуйста, исправьте ошибки в форме.")
    else:
        form = AuthenticationForm()
    
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logger.info(f"Пользователь {request.user.username} вышел из системы")
    logout(request)
    messages.success(request, "Вы успешно вышли из системы.")
    return redirect('employer:login')

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False) # Создаем объект User, но не сохраняем в БД сразу
            user.set_password(form.cleaned_data['password']) # Хэшируем пароль
            user.save() # Сохраняем пользователя в БД
            login(request, user, backend='django.contrib.auth.backends.ModelBackend') # Автоматически логиним пользователя после регистрации
            #logger.info(f"Зарегистрирован пользователь {user.username} с ролью {user.role}")
            return redirect('employer:home')
        else:
            messages.error(request, "Пожалуйста, исправьте ошибки в форме.")
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})