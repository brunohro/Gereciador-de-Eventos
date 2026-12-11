from django.shortcuts import render
from .models import Event
from .forms import EventModelForm
from django.utils import timezone
from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    CreateView,
    DetailView,
    UpdateView,
    DeleteView
)

class EventListView(ListView):
    model = Event
    template_name = 'eventos/index.html'
    context_object_name = 'events'
    ordering = ['nome']

    def get_queryset(self):
        return Event.objects.filter(
            date__gte=timezone.localdate()
        ).order_by('date')

class EventDetailView(DetailView):
    model = Event
    template_name = 'eventos/detail.html'
    context_object_name = 'event'

class EventCreateView(CreateView):
    model = Event
    form_class = EventModelForm
    template_name = 'eventos/forms.html'

    def get_success_url(self):
        return reverse_lazy(
            'eventos:detail',
            kwargs={'pk': self.object.pk}
        )

class EventUpdateView(UpdateView):
    model = Event
    form_class = EventModelForm
    template_name = 'eventos/forms.html'
    get_success_url = reverse_lazy('eventos:index')

class EventDeleteView(DeleteView):
    model = Event
    template_name = 'eventos/confirm_delete.html'
    success_url = 'eventos:index'


