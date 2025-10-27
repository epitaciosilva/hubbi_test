import json

import redis
from drf_spectacular.utils import extend_schema

from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from django.conf import settings

from .filters import AutoPartFilter
from .models import AutoPart
from .permission import AutoPartPermission
from .serializers import AutoPartSerializer
from .tasks import task_import_autoparts_csv


class AutoPartViewSet(viewsets.ModelViewSet):
    queryset = AutoPart.objects.all()
    serializer_class = AutoPartSerializer
    filter_class = AutoPartFilter
    permission_classes = [AutoPartPermission]

    @extend_schema(
        request={
            'multipart/form-data': {
                'type': 'object',
                'properties': {
                    'file': {'type': 'string', 'format': 'binary'},
                },
            }
        },
        responses={204: None},
        methods=["POST"],
    )
    @action(detail=False, methods=['post'])
    def import_csv(self, request):
        """
        -- This endpoint is asynchronous for import autoparts csv
        """
        file = request.FILES['file']

        try:
            file_data = file.read().decode('utf-8')
        except Exception as e:
            return Response({"error": f"Error to read the file {e}"})

        redis_connection = None
        try:
            task = task_import_autoparts_csv.apply_async((file_data,))

            # Setting the task_id into redis
            redis_connection = redis.from_url(settings.BROKER_URL, decode_responses=True)
            redis_connection.hmset(f'task_{task.id}', {"status": 'running'})

            return Response({"details": "CSV import started!", "task_id": task.id})
        except Exception as e:
            return Response({"error": f"An error occurred: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        finally:
            if redis_connection is not None:
                redis_connection.close()


class TaskViewSet(viewsets.GenericViewSet):
    def get_queryset(self):
        return []

    @action(detail=True, methods=['get'])
    def task(self, request, pk):
        redis_connection = None

        try:
            # Setting the task_id into redis
            redis_connection = redis.from_url(settings.BROKER_URL, decode_responses=True)
            task = redis_connection.hgetall(f'task_{pk}')
            errors = task.get('errors', None)
            if errors is not None:
                task['errors'] = json.loads(errors)

            return Response({"details": task})
        except Exception as e:
            return Response({"error": f"An error occurred: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        finally:
            if redis_connection is not None:
                redis_connection.close()
