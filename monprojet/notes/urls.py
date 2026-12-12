from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import NoteViewSet, railway_test

router = DefaultRouter()
router.register(r'notes', NoteViewSet, basename='note')
urlpatterns = [
    path('', include(router.urls)),
    path('test-railway/', railway_test, name='railway_test'),
    ]
