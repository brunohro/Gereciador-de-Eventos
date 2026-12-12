from django.shortcuts import render
from .models import Event
from .forms import EventModelForm, TicketFormSet
from django.utils import timezone
from django.urls import reverse_lazy

from django.db import transaction
from django.http import HttpResponseRedirect

from django.views.generic import (
    ListView,
    CreateView,
    DetailView,
    UpdateView,
    DeleteView
)

class TicketFormSetMixin:
    def get_formset(self):
        if self.request.method == 'POST':
            return TicketFormSet(
                self.request.POST,
                instance=self.object
            )

        return TicketFormSet(
            instance=self.object
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['formset'] = kwargs.get(
            'formset',
            self.get_formset()
        )

        return context

    def form_valid(self, form):
        formset = self.get_formset()

        if formset.is_valid():
            with transaction.atomic():

                form.instance.author = self.request.user

                self.object = form.save()

                formset.instance = self.object
                formset.save()

            return HttpResponseRedirect(
                self.get_success_url()
            )

        return self.render_to_response(
            self.get_context_data(
                form=form,
                formset=formset
            )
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

class EventCreateView(TicketFormSetMixin, CreateView):
    model = Event
    form_class = EventModelForm
    template_name = 'eventos/forms.html'

    def get_success_url(self):
        return reverse_lazy(
            'eventos:detail',
            kwargs={'pk': self.object.pk}
        )

class EventUpdateView(UpdateView, TicketFormSetMixin):
    model = Event
    form_class = EventModelForm
    template_name = 'eventos/forms.html'
    get_success_url = reverse_lazy('eventos:index')

class EventDeleteView(DeleteView):
    model = Event
    template_name = 'eventos/confirm_delete.html'
    success_url = 'eventos:index'


