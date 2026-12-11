from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import EventCreateView, EventUpdateView, EventListView, EventDeleteView, EventDetailView

app_name = 'eventos'

urlpatterns = [
    path('', EventListView.as_view(), name='index'),
    path('create/', EventCreateView.as_view(), name='create'),
    path('<int:pk>/update', EventUpdateView.as_view(), name='update'),
    path('<int:pk>/detail', EventDetailView.as_view(), name='detail'),
    path('<int:pk>/remover', EventDeleteView.as_view(), name='remover'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) # servindo a mídia com static somente quando DEBUG for verdadeiro

    