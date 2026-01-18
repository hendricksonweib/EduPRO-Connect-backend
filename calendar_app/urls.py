from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, NoticeViewSet

router = DefaultRouter()
router.register(r'events', EventViewSet)
router.register(r'notices', NoticeViewSet)

urlpatterns = [
    path('communication/', include(router.urls)),
]
