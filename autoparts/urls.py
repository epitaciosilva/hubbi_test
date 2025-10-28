from rest_framework_swagger.views import get_swagger_view

from rest_framework.routers import DefaultRouter

from django.urls import include, path

from autoparts.views import AutoPartViewSet, TaskViewSet

router = DefaultRouter()
router.register(r'autoparts', AutoPartViewSet)
router.register(r'task', TaskViewSet, basename='task')

schema_view = get_swagger_view(title='Teste')

urlpatterns = [path('', include(router.urls))]
