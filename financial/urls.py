from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MonthlyFeeViewSet

router = DefaultRouter()
router.register(r'fees', MonthlyFeeViewSet)

urlpatterns = [
    path('financial/', include(router.urls)),
]
