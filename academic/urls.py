from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, TeacherViewSet, ClassroomViewSet, DisciplineViewSet, GradeViewSet, DashboardStatsView

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'teachers', TeacherViewSet)
router.register(r'classes', ClassroomViewSet)
router.register(r'subjects', DisciplineViewSet)
router.register(r'grades', GradeViewSet)

urlpatterns = [
    path('academic/', include(router.urls)),
    path('dashboard/stats/', DashboardStatsView.as_view(), name='dashboard-stats'),
]
