from rest_framework import viewsets, views, response
from django.db.models import Avg, Count
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from .models import Student, Teacher, Classroom, Discipline, Grade
from .serializers import StudentSerializer, TeacherSerializer, ClassroomSerializer, DisciplineSerializer, GradeSerializer

class DisciplineViewSet(viewsets.ModelViewSet):
    queryset = Discipline.objects.all()
    serializer_class = DisciplineSerializer

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.prefetch_related('disciplines')
    serializer_class = TeacherSerializer

class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.select_related('responsible_teacher')
    serializer_class = ClassroomSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.select_related('classroom')
    serializer_class = StudentSerializer

    def perform_create(self, serializer):
        student = serializer.save()
        
        if student.monthly_fee > 0:
            from financial.models import MonthlyFee
            from datetime import date
            import calendar

            today = date.today()
            due_day = student.due_day
            
            target_year = today.year
            target_month = today.month

            if today.day > due_day:
                if target_month == 12:
                    target_month = 1
                    target_year += 1
                else:
                    target_month += 1
            
            last_day = calendar.monthrange(target_year, target_month)[1]
            actual_due_day = min(due_day, last_day)
            
            due_date = date(target_year, target_month, actual_due_day)
            
            month_names = {
                1: 'Janeiro', 2: 'Fevereiro', 3: 'Março', 4: 'Abril',
                5: 'Maio', 6: 'Junho', 7: 'Julho', 8: 'Agosto',
                9: 'Setembro', 10: 'Outubro', 11: 'Novembro', 12: 'Dezembro'
            }
            month_str = f"{month_names[target_month]}/{target_year}"

            MonthlyFee.objects.create(
                student=student,
                month=month_str,
                due_date=due_date,
                value=student.monthly_fee,
                status='pendente'
            )

class GradeViewSet(viewsets.ModelViewSet):
    queryset = Grade.objects.select_related('student', 'discipline', 'student__classroom')
    serializer_class = GradeSerializer

@method_decorator(cache_page(60 * 5), name='dispatch')
class DashboardStatsView(views.APIView):
    def get(self, request):
        # 1. KPIs
        total_students = Student.objects.count()
        active_classes = Classroom.objects.filter(status='ativa').count()
        avg_grade = Grade.objects.aggregate(Avg('value'))['value__avg'] or 0
        
        # Calculate subjects in alert (average < 7.0)
        disciplines_avg = Grade.objects.values('discipline__name').annotate(avg=Avg('value'))
        subjects_at_risk = disciplines_avg.filter(avg__lt=7.0).count()

        # 2. Performance by Discipline
        performance_per_discipline = []
        for d in disciplines_avg:
            avg = d['avg']
            status = 'excelente' if avg >= 9 else 'bom' if avg >= 8 else 'medio' if avg >= 7 else 'alerta'
            performance_per_discipline.append({
                'nome': d['discipline__name'],
                'nota': round(float(avg), 1),
                'status': status
            })

        # 3. Class Rankings
        class_rankings = Grade.objects.values('student__classroom__name')\
            .annotate(avg=Avg('value'), alunos_count=Count('student', distinct=True))\
            .filter(student__classroom__isnull=False)\
            .order_by('-avg')[:4]
        
        ranking_turmas = [{
            'nome': item['student__classroom__name'],
            'media': round(float(item['avg']), 1),
            'alunos': item['alunos_count']
        } for item in class_rankings]

        # 4. Student Highlights
        top_students = Grade.objects.values('student__name', 'student__classroom__name', 'student__avatar')\
            .annotate(avg=Avg('value'))\
            .order_by('-avg')[:4]
            
        alunos_destaque = [{
            'nome': item['student__name'],
            'turma': item['student__classroom__name'],
            'media': round(float(item['avg']), 1),
            'avatar': item['student__avatar'] if item['student__avatar'] else ""
        } for item in top_students]

        return response.Response({
            'kpis': [
                {
                    'title': "Média Global",
                    'value': f"{avg_grade:.1f}",
                    'description': "+0.2 pontos vs. mês anterior", # Placeholder comparison
                    'icon': 'TrendingUp',
                    'color': "text-green-600",
                    'bg': "bg-green-100 dark:bg-green-900/20"
                },
                {
                    'title': "Frequência Geral",
                    'value': "96%", # Placeholder
                    'description': "Estável comparado à semana passada",
                    'icon': 'Users',
                    'color': "text-blue-600",
                    'bg': "bg-blue-100 dark:bg-blue-900/20"
                },
                {
                    'title': "Matérias em Alerta",
                    'value': str(subjects_at_risk),
                    'description': "Matérias com média abaixo de 7.0",
                    'icon': 'AlertTriangle',
                    'color': "text-orange-600",
                    'bg': "bg-orange-100 dark:bg-orange-900/20"
                },
                {
                    'title': "Turmas Ativas",
                    'value': str(active_classes),
                    'description': "Total de turmas cadastradas",
                    'icon': 'GraduationCap',
                    'color': "text-purple-600",
                    'bg': "bg-purple-100 dark:bg-purple-900/20"
                }
            ],
            'performance_per_discipline': performance_per_discipline,
            'ranking_turmas': ranking_turmas,
            'alunos_destaque': alunos_destaque
        })
