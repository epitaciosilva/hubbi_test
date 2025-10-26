from rest_framework import viewsets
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
        file = request.FILE.get('file')

        try:
            file_data = file.read()
        except Exception as e:
            return Response({"error": f"Error to read the file {e}"})

        task = import_autoparts_csv.apply_async((file_data,))
        return Response({
            "details": "CSV import started!",
            "task_id": task.id
        })
