from django.db import models
from django.core.validators import (
    MinLengthValidator,
    MinValueValidator, 
    MaxValueValidator,
    FileExtensionValidator,
)

from .validators import validar_data, validar_tamanho_arquivo

class Event(models.Model):
    title = models.CharField(validators=[MinLengthValidator(5)])
    date = models.DateField(validators=[validar_data])
    capacity = models.PositiveBigIntegerField(validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField(default=False)
    link = models.URLField(blank=True, null=True)
    banner = models.ImageField(
        upload_to='banners/',
        blank=True,
        null=True,
        validators=[validar_tamanho_arquivo, FileExtensionValidator(['jpg', 'jpegs', 'png'])]
        )

class Ticket(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='tickets')
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])

    def __str__(self):
        return self.name
