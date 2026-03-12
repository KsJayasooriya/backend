from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReportViewSet, ReportCategoryViewSet

router = DefaultRouter()
router.register(r'reports', ReportViewSet)
router.register(r'categories', ReportCategoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
