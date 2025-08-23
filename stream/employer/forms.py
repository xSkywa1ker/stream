from django import forms

class VacancyForm(forms.Form):
    title = forms.CharField(max_length=255, required=True, label='Title')
    description = forms.CharField(widget=forms.Textarea, label='Description')
    context = forms.DecimalField(widget=forms.Textarea, label='Context got AI')

    # Добавьте другие поля по необходимости

    def __str__(self):
        return self.title