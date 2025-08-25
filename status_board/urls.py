from rest_framework.routers import DefaultRouter
# from rest_framework_nested import routers
from django.urls import include, path
from status_board.views import ProjectViewSet
router = DefaultRouter()

router.register(r'projects', ProjectViewSet, basename='projects')


urlpatterns = [
    path('', include(router.urls)),
]