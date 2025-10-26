from celery import shared_task

from .models import AutoPart


@shared_task(acks_late=True)
def restock_autoparts():
    """
        - Todas as peças devem ter a quantidade ajustada para um mínimo de 10
        unidades caso estejam abaixo desse valor.
    """
    AutoPart.objects.filter(quantity__lt=10).update(quantity=10)
