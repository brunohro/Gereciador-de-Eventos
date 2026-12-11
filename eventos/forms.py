from django import forms
from .models import Event


class EventModelForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date', 'capacity', 'is_online', 'link', 'banner']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_titulo(self):
        title = self.cleaned_data['title']
        return title.strip()

    def clean(self): #se is_online estiver marcado e link estiver vazio, ligue o erro ao campo.
        self.cleaned_data = super().clean()

        is_online = self.cleaned_data.get('is_online')
        link = self.cleaned_data.get('link')

        if is_online and not link:
            self.add_error('link', 'Eventos online precisam de um link')

        return self.cleaned_data


