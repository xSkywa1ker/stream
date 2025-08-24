from django import forms
from .models.user import User

class VacancyForm(forms.Form):
    title = forms.CharField(max_length=255, required=True, label='Title')
    description = forms.CharField(widget=forms.Textarea, label='Description')
    context = forms.CharField(widget=forms.Textarea, label='Context got AI')

    # Добавьте другие поля по необходимости

    def __str__(self):
        return self.title
    
class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label='Пароль')
    confirm_password = forms.CharField(widget=forms.PasswordInput, label='Подтвердите пароль')
    role = forms.ChoiceField(
            choices=User.ROLE_CHOICES,
            widget=forms.RadioSelect,
            label='Роль',
            initial='worker'
        )
    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'age', 'contact']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password != confirm_password:
            raise forms.ValidationError("Пароли не совпадают")
        return cleaned_data