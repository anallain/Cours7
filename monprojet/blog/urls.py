from rest_framework.routers import DefaultRouter
from django.urls import path, include
from . import views
from .views import ArticleViewSet

router = DefaultRouter()
router.register(r'articles', ArticleViewSet, basename='article')
urlpatterns = [
    path('', include(router.urls)), 
    path('test-referrer/', views.Referrer_test, name='referrer_test'),
    ]
