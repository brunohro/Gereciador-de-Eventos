from django.db import models
from django.core.validators import (
    MinLengthValidator,
    MinValueValidator, 
    MaxValueValidator,
)

from .validators import validar_data, validar_tamanho_arquivo

class Event(models.Model):
    title = models.CharField(validators=[MinValueValidator(5)])
    date = models.DateField(validators=[validar_data])
    capacity = models.PositiveBigIntegerField(validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField(default=False)
    link = models.URLField(blank=True, null=True)
