import redis
from django.conf import settings
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .filters import AutoPartFilter
from .models import AutoPart
from .serializers import AutoPartSerializer
from .tasks import import_autoparts_csv


class AutoPartViewSet(viewsets.ModelViewSet):
    queryset = AutoPart.objects.all()
    serializer_class = AutoPartSerializer
    filter_class = AutoPartFilter

    @action(detail=False, methods=['post'])
    def import_csv(self, request):
        """
            -- This endpoint is asynchronous for import autoparts csv 
        """
        file = request.FILE.get('file')

        try:
            file_data = file.read()
        except Exception as e:
            return Response({"error": f"Error to read the file {e}"})

        redis_connection = None
        try:
            task = import_autoparts_csv.apply_async((file_data,))

            # Setting the task_id into redis
            redis_connection = redis.from_url(settings.BROKER_URL, decode_responses=True)
            redis_connection.hmset(f'task_{task.id}', {"status": 'running'})

            return Response({
                "details": "CSV import started!",
                "task_id": task.id
            })
        except Exception as e:
            return Response(
                {"error": f"An error occurred: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        finally:
            redis_connection.close()
