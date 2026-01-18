from django.core.management.base import BaseCommand
from academic.models import Teacher, Student, Classroom, Discipline
from datetime import date

class Command(BaseCommand):
    help = 'Seeds the database with test data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Create Disciplines
        disciplines_names = ['Matemática', 'Português', 'História', 'Geografia', 'Ciências', 'Artes', 'Educação Física']
        disciplines = {}
        for name in disciplines_names:
            discipline, created = Discipline.objects.get_or_create(name=name)
            disciplines[name] = discipline
            if created:
                self.stdout.write(f'Created Discipline: {name}')

        # Create Teachers
        teachers_data = [
            {
                'name': 'Carlos Roberto Santos',
                'registration': 'PROF001',
                'education': 'Licenciatura em Matemática',
                'phone': '(11) 98888-7777',
                'status': 'ativo',
                'disciplines': ['Matemática']
            },
            {
                'name': 'Ana Paula Ferreira',
                'registration': 'PROF002',
                'education': 'Mestrado em Letras',
                'phone': '(11) 97777-6666',
                'status': 'ativo',
                'disciplines': ['Português', 'Artes']
            },
            {
                'name': 'Ricardo Oliveira Silva',
                'registration': 'PROF003',
                'education': 'Doutorado em História',
                'phone': '(11) 96666-5555',
                'status': 'ativo',
                'disciplines': ['História', 'Geografia']
            }
        ]

        created_teachers = []
        for data in teachers_data:
            teacher_disciplines = data.pop('disciplines')
            teacher, created = Teacher.objects.get_or_create(
                registration=data['registration'],
                defaults=data
            )
            for d_name in teacher_disciplines:
                teacher.disciplines.add(disciplines[d_name])
            
            created_teachers.append(teacher)
            if created:
                self.stdout.write(f'Created Teacher: {teacher.name}')

        # Create Classrooms
        classrooms_data = [
            {'name': '1º Ano A', 'period': 'Matutino', 'year': 2024, 'responsible_teacher': created_teachers[0]},
            {'name': '2º Ano B', 'period': 'Vespertino', 'year': 2024, 'responsible_teacher': created_teachers[1]},
            {'name': '3º Ano C', 'period': 'Matutino', 'year': 2024, 'responsible_teacher': created_teachers[2]},
        ]

        created_classrooms = []
        for data in classrooms_data:
            classroom, created = Classroom.objects.get_or_create(
                name=data['name'],
                year=data['year'],
                defaults=data
            )
            created_classrooms.append(classroom)
            if created:
                self.stdout.write(f'Created Classroom: {classroom.name}')

        # Create Students
        students_data = [
            {'name': 'João Victor Lima', 'registration': 'ALU001', 'guardian': 'Maria Lima', 'phone': '(11) 95555-4444', 'classroom': created_classrooms[0]},
            {'name': 'Beatriz Souza', 'registration': 'ALU002', 'guardian': 'Pedro Souza', 'phone': '(11) 94444-3333', 'classroom': created_classrooms[0]},
            {'name': 'Lucas Gabriel Costa', 'registration': 'ALU003', 'guardian': 'Sonia Costa', 'phone': '(11) 93333-2222', 'classroom': created_classrooms[1]},
            {'name': 'Mariana Rocha', 'registration': 'ALU004', 'guardian': 'Jorge Rocha', 'phone': '(11) 92222-1111', 'classroom': created_classrooms[1]},
            {'name': 'Pedro Henrique Silva', 'registration': 'ALU005', 'guardian': 'Ana Silva', 'phone': '(11) 91111-0000', 'classroom': created_classrooms[2]},
        ]

        for data in students_data:
            student, created = Student.objects.get_or_create(
                registration=data['registration'],
                defaults=data
            )
            if created:
                self.stdout.write(f'Created Student: {student.name}')

        self.stdout.write(self.style.SUCCESS('Successfully seeded test data'))
