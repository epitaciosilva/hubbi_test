from django.urls import include, path
from rest_framework.routers import DefaultRouter

from autoparts.views import AutoPartViewSet

router = DefaultRouter()
router.register(r'autoparts', AutoPartViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
