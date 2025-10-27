import json

import redis
from celery import shared_task
from django.conf import settings

from .models import AutoPart
from .utils import import_autoparts_csv


@shared_task(acks_late=True)
def task_restock_autoparts():
    """
        - Todas as peças devem ter a quantidade ajustada para um mínimo de 10
        unidades caso estejam abaixo desse valor.
    """
    AutoPart.objects.filter(quantity__lt=10).update(quantity=10)


@shared_task(acks_late=True)
def task_import_autoparts_csv(sheet):
    """
        - O CSV deve conter os dados na seguinte ordem: Nome, Descrição, Preço, Quantidade
    """
    task_id = task_import_autoparts_csv.request.id
    redis_connection = None

    try:
        redis_connection = redis.from_url(settings.BROKER_URL, decode_responses=True)
        task = redis_connection.hgetall(f'task_{task_id}')

        errors = import_autoparts_csv(sheet)

        if len(errors) == 0:
            task['status'] = 'completed'
            task['message'] = 'Spreadsheet imported with success'
        else:
            task['status'] = 'partial'
            task['message'] = 'Some spreadsheet AutoParts were not imported'
            task['errors'] = json.dumps(errors)

        redis_connection.hmset(f'task_{task_id}', task)
    except Exception as e:
        if redis_connection is not None:
            task['status'] = 'error'
            task['message'] = str(e)
            redis_connection.hmset(f'task_{task_id}', task)
    finally:
        if redis_connection is not None:
            redis_connection.close()
