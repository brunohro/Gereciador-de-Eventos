from django.core.exceptions import ValidationError
from datetime import date

def validar_data(valor):
    hoje = date.today()

    if valor < hoje:
        raise ValidationError(
            'A data não pode ser anterior a hoje'
        )

def validar_tamanho_arquivo(file):
    max_size = 2 * 1024 * 1024 #2MB

    if file.size > max_size:
        raise ValidationError("O arquivo não pode ultrapassar 2 MB")