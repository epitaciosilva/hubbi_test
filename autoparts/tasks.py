import csv

from celery import shared_task

from .models import AutoPart


@shared_task(acks_late=True)
def restock_autoparts():
    """
        - Todas as peças devem ter a quantidade ajustada para um mínimo de 10
        unidades caso estejam abaixo desse valor.
    """
    AutoPart.objects.filter(quantity__lt=10).update(quantity=10)


@shared_task(acks_late=True)
def import_autoparts_csv(sheet):
    """
        - O CSV deve conter os dados na seguinte ordem: Nome, Descrição, Preço, Quantidade
    """
    parts = csv.reader(sheet)
    for part in parts:
        try:
            AutoPart.objects.get_or_create(
                name=part[0],
                price=part[1],
                quantity=part[2],
                description=part[3]
            )
        except Exception as e:
            print(f"Problem to import {part}: {e}")
