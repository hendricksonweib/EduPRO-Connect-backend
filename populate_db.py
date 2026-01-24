"""
Script para popular o banco de dados de desenvolvimento com dados fictícios
Execute: python manage.py shell < populate_db.py
"""

import os
import django
from datetime import datetime, timedelta, date
from decimal import Decimal
import random

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.models import User, Role, Permission, UserRole
from academic.models import (
    Discipline, Teacher, Classroom, Student, Grade, 
    ClassroomSubject, LearningContent
)
from financial.models import MonthlyFee
from calendar_app.models import Event, Notice

print("🚀 Iniciando população do banco de dados...")
print("=" * 60)

# ============================================================================
# 1. CRIAR USUÁRIOS
# ============================================================================
print("\n👥 Criando usuários...")

users_data = [
    {
        'username': 'admin',
        'email': 'admin@edupro.com',
        'first_name': 'Admin',
        'last_name': 'Sistema',
        'password': '@Aa123456',
        'role': 'ADMINISTRATIVO',
        'is_staff': True,
        'is_superuser': True
    },
    {
        'username': 'maria.silva',
        'email': 'maria.silva@edupro.com',
        'first_name': 'Maria',
        'last_name': 'Silva',
        'password': '123456',
        'role': 'OPERACIONAL',
        'is_staff': True,
        'is_superuser': False
    },
    {
        'username': 'joao.santos',
        'email': 'joao.santos@edupro.com',
        'first_name': 'João',
        'last_name': 'Santos',
        'password': '123456',
        'role': 'FINANCEIRO',
        'is_staff': True,
        'is_superuser': False
    },
]

for user_data in users_data:
    user, created = User.objects.get_or_create(
        username=user_data['username'],
        defaults={
            'email': user_data['email'],
            'first_name': user_data['first_name'],
            'last_name': user_data['last_name'],
            'role': user_data['role'],
            'is_staff': user_data['is_staff'],
            'is_superuser': user_data['is_superuser'],
            'is_active': True
        }
    )
    user.set_password(user_data['password'])
    user.save()
    status = "✅ Criado" if created else "⚠️  Atualizado"
    print(f"{status}: {user.username} ({user.role})")

# ============================================================================
# 2. CRIAR DISCIPLINAS
# ============================================================================
print("\n📚 Criando disciplinas...")

disciplines_names = [
    'Matemática', 'Português', 'História', 'Geografia', 
    'Ciências', 'Inglês', 'Educação Física', 'Artes',
    'Física', 'Química', 'Biologia', 'Filosofia'
]

disciplines = []
for name in disciplines_names:
    discipline, created = Discipline.objects.get_or_create(name=name)
    disciplines.append(discipline)
    status = "✅" if created else "⚠️"
    print(f"{status} {name}")

# ============================================================================
# 3. CRIAR PROFESSORES
# ============================================================================
print("\n👨‍🏫 Criando professores...")

teachers_data = [
    {
        'name': 'Prof. Carlos Eduardo Silva',
        'registration': 'PROF001',
        'education': 'Mestrado em Matemática',
        'birth_date': date(1985, 3, 15),
        'cpf': '123.456.789-01',
        'rg': '12.345.678-9',
        'email': 'carlos.silva@edupro.com',
        'phone': '(11) 98765-4321',
        'admission_date': date(2020, 2, 1),
        'disciplines': ['Matemática', 'Física'],
        'bank': 'Banco do Brasil',
        'agency': '1234-5',
        'account': '12345-6',
        'pix': 'carlos.silva@edupro.com'
    },
    {
        'name': 'Profa. Ana Paula Costa',
        'registration': 'PROF002',
        'education': 'Licenciatura em Letras',
        'birth_date': date(1990, 7, 22),
        'cpf': '234.567.890-12',
        'rg': '23.456.789-0',
        'email': 'ana.costa@edupro.com',
        'phone': '(11) 98765-4322',
        'admission_date': date(2019, 3, 15),
        'disciplines': ['Português', 'Inglês'],
        'bank': 'Itaú',
        'agency': '2345-6',
        'account': '23456-7',
        'pix': '(11) 98765-4322'
    },
    {
        'name': 'Prof. Roberto Almeida',
        'registration': 'PROF003',
        'education': 'Licenciatura em História',
        'birth_date': date(1982, 11, 8),
        'cpf': '345.678.901-23',
        'rg': '34.567.890-1',
        'email': 'roberto.almeida@edupro.com',
        'phone': '(11) 98765-4323',
        'admission_date': date(2018, 8, 20),
        'disciplines': ['História', 'Geografia'],
        'bank': 'Caixa Econômica',
        'agency': '3456-7',
        'account': '34567-8',
        'pix': '345.678.901-23'
    },
    {
        'name': 'Profa. Juliana Ferreira',
        'registration': 'PROF004',
        'education': 'Licenciatura em Ciências Biológicas',
        'birth_date': date(1988, 5, 30),
        'cpf': '456.789.012-34',
        'rg': '45.678.901-2',
        'email': 'juliana.ferreira@edupro.com',
        'phone': '(11) 98765-4324',
        'admission_date': date(2021, 1, 10),
        'disciplines': ['Ciências', 'Biologia'],
        'bank': 'Santander',
        'agency': '4567-8',
        'account': '45678-9',
        'pix': 'juliana.ferreira@edupro.com'
    },
    {
        'name': 'Prof. Marcos Henrique',
        'registration': 'PROF005',
        'education': 'Licenciatura em Educação Física',
        'birth_date': date(1992, 9, 12),
        'cpf': '567.890.123-45',
        'rg': '56.789.012-3',
        'email': 'marcos.henrique@edupro.com',
        'phone': '(11) 98765-4325',
        'admission_date': date(2022, 2, 1),
        'disciplines': ['Educação Física'],
        'bank': 'Bradesco',
        'agency': '5678-9',
        'account': '56789-0',
        'pix': '(11) 98765-4325'
    },
]

teachers = []
for teacher_data in teachers_data:
    teacher, created = Teacher.objects.get_or_create(
        registration=teacher_data['registration'],
        defaults={
            'name': teacher_data['name'],
            'education': teacher_data['education'],
            'birth_date': teacher_data['birth_date'],
            'cpf': teacher_data['cpf'],
            'rg': teacher_data['rg'],
            'email': teacher_data['email'],
            'phone': teacher_data['phone'],
            'admission_date': teacher_data['admission_date'],
            'bank': teacher_data['bank'],
            'agency': teacher_data['agency'],
            'account': teacher_data['account'],
            'pix': teacher_data['pix'],
            'status': 'ativo'
        }
    )
    
    # Adicionar disciplinas
    for disc_name in teacher_data['disciplines']:
        disc = Discipline.objects.get(name=disc_name)
        teacher.disciplines.add(disc)
    
    teachers.append(teacher)
    status = "✅ Criado" if created else "⚠️  Atualizado"
    print(f"{status}: {teacher.name}")

# ============================================================================
# 4. CRIAR TURMAS
# ============================================================================
print("\n🏫 Criando turmas...")

classrooms_data = [
    {'name': '1º Ano A', 'period': 'Matutino', 'year': 2026, 'teacher_idx': 0},
    {'name': '1º Ano B', 'period': 'Vespertino', 'year': 2026, 'teacher_idx': 1},
    {'name': '2º Ano A', 'period': 'Matutino', 'year': 2026, 'teacher_idx': 2},
    {'name': '3º Ano A', 'period': 'Matutino', 'year': 2026, 'teacher_idx': 3},
    {'name': '3º Ano B', 'period': 'Vespertino', 'year': 2026, 'teacher_idx': 4},
]

classrooms = []
for classroom_data in classrooms_data:
    classroom, created = Classroom.objects.get_or_create(
        name=classroom_data['name'],
        year=classroom_data['year'],
        defaults={
            'period': classroom_data['period'],
            'responsible_teacher': teachers[classroom_data['teacher_idx']],
            'status': 'ativa'
        }
    )
    classrooms.append(classroom)
    status = "✅ Criado" if created else "⚠️  Atualizado"
    print(f"{status}: {classroom.name} - {classroom.period}")

# ============================================================================
# 5. CRIAR MATÉRIAS DAS TURMAS
# ============================================================================
print("\n📖 Associando matérias às turmas...")

for classroom in classrooms:
    # Cada turma terá 6-8 matérias
    num_subjects = random.randint(6, 8)
    selected_disciplines = random.sample(disciplines, num_subjects)
    
    for discipline in selected_disciplines:
        # Encontrar um professor que ensina essa disciplina
        available_teachers = Teacher.objects.filter(disciplines=discipline)
        if available_teachers.exists():
            teacher = random.choice(available_teachers)
            
            classroom_subject, created = ClassroomSubject.objects.get_or_create(
                classroom=classroom,
                discipline=discipline,
                defaults={
                    'teacher': teacher,
                    'workload': random.choice([40, 60, 80])
                }
            )
            status = "✅" if created else "⚠️"
            print(f"{status} {classroom.name}: {discipline.name} - {teacher.name}")

# ============================================================================
# 6. CRIAR ALUNOS
# ============================================================================
print("\n👨‍🎓 Criando alunos...")

first_names = [
    'Lucas', 'Matheus', 'Pedro', 'Gabriel', 'Rafael', 'Felipe', 'Bruno', 'Thiago',
    'Ana', 'Beatriz', 'Camila', 'Daniela', 'Eduarda', 'Fernanda', 'Gabriela', 'Helena',
    'Isabella', 'Julia', 'Larissa', 'Mariana', 'Natália', 'Olivia', 'Paula', 'Rafaela'
]

last_names = [
    'Silva', 'Santos', 'Oliveira', 'Souza', 'Rodrigues', 'Ferreira', 'Alves', 'Pereira',
    'Lima', 'Gomes', 'Costa', 'Ribeiro', 'Martins', 'Carvalho', 'Rocha', 'Almeida'
]

guardians = [
    'Maria Silva', 'João Santos', 'Ana Oliveira', 'Carlos Souza', 'Patricia Rodrigues',
    'Roberto Ferreira', 'Juliana Alves', 'Marcos Pereira', 'Fernanda Lima', 'Paulo Gomes'
]

students = []
student_count = 1

for classroom in classrooms:
    # Cada turma terá entre 15 e 25 alunos
    num_students = random.randint(15, 25)
    
    for i in range(num_students):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        registration = f"ALU{student_count:04d}"
        
        # Data de nascimento entre 6 e 18 anos atrás
        years_ago = random.randint(6, 18)
        birth_date = date.today() - timedelta(days=years_ago*365 + random.randint(0, 365))
        
        student, created = Student.objects.get_or_create(
            registration=registration,
            defaults={
                'name': name,
                'classroom': classroom,
                'birth_date': birth_date,
                'rg': f"{random.randint(10, 99)}.{random.randint(100, 999)}.{random.randint(100, 999)}-{random.randint(0, 9)}",
                'cpf': f"{random.randint(100, 999)}.{random.randint(100, 999)}.{random.randint(100, 999)}-{random.randint(10, 99)}",
                'cep': f"{random.randint(10000, 99999)}-{random.randint(100, 999)}",
                'address': f"Rua {random.choice(['das Flores', 'Principal', 'Central', 'do Comércio'])}, {random.randint(1, 999)}",
                'guardian': random.choice(guardians),
                'phone': f"(11) 9{random.randint(1000, 9999)}-{random.randint(1000, 9999)}",
                'responsible1_name': random.choice(guardians),
                'responsible2_name': random.choice(guardians),
                'status': 'ativo',
                'monthly_fee': Decimal(random.choice(['450.00', '500.00', '550.00', '600.00'])),
                'due_day': random.choice([5, 10, 15])
            }
        )
        students.append(student)
        student_count += 1
        
        if created:
            print(f"✅ {student.name} - {classroom.name}")

print(f"\n📊 Total de alunos criados: {len(students)}")

# ============================================================================
# 7. CRIAR NOTAS
# ============================================================================
print("\n📝 Criando notas para os alunos...")

grade_count = 0
for student in students:
    if student.classroom:
        # Pegar as matérias da turma do aluno
        classroom_subjects = ClassroomSubject.objects.filter(classroom=student.classroom)
        
        for cs in classroom_subjects:
            # Criar 2-4 notas por matéria
            num_grades = random.randint(2, 4)
            for _ in range(num_grades):
                grade_value = Decimal(random.uniform(5.0, 10.0)).quantize(Decimal('0.01'))
                Grade.objects.create(
                    student=student,
                    discipline=cs.discipline,
                    value=grade_value
                )
                grade_count += 1

print(f"✅ {grade_count} notas criadas")

# ============================================================================
# 8. CRIAR CONTEÚDOS DE APRENDIZAGEM
# ============================================================================
print("\n📚 Criando conteúdos de aprendizagem...")

content_titles = {
    'Matemática': ['Equações do 1º Grau', 'Geometria Básica', 'Frações e Decimais', 'Álgebra Linear'],
    'Português': ['Gramática Essencial', 'Literatura Brasileira', 'Redação', 'Interpretação de Texto'],
    'História': ['Brasil Colônia', 'Revolução Industrial', 'Segunda Guerra Mundial', 'História Contemporânea'],
    'Geografia': ['Cartografia', 'Geopolítica', 'Clima e Vegetação', 'Urbanização'],
    'Ciências': ['Sistema Solar', 'Corpo Humano', 'Ecossistemas', 'Energia e Matéria'],
    'Física': ['Mecânica', 'Termodinâmica', 'Óptica', 'Eletromagnetismo'],
    'Química': ['Tabela Periódica', 'Reações Químicas', 'Química Orgânica', 'Estequiometria'],
    'Biologia': ['Citologia', 'Genética', 'Evolução', 'Ecologia'],
}

content_count = 0
classroom_subjects = ClassroomSubject.objects.all()

for cs in classroom_subjects:
    discipline_name = cs.discipline.name
    if discipline_name in content_titles:
        titles = content_titles[discipline_name]
        
        for idx, title in enumerate(titles[:3]):  # 3 conteúdos por matéria
            content_type = random.choice(['pdf', 'video', 'link', 'text'])
            
            content_data = {
                'classroom_subject': cs,
                'title': title,
                'description': f'Material didático sobre {title}',
                'content_type': content_type,
                'order': idx,
                'is_published': True
            }
            
            if content_type == 'link':
                content_data['external_url'] = 'https://www.youtube.com/watch?v=example'
            elif content_type == 'text':
                content_data['text_content'] = f'Conteúdo detalhado sobre {title}...'
            
            LearningContent.objects.create(**content_data)
            content_count += 1

print(f"✅ {content_count} conteúdos criados")

# ============================================================================
# 9. CRIAR MENSALIDADES
# ============================================================================
print("\n💰 Criando mensalidades...")

months = [
    'Janeiro/2026', 'Fevereiro/2026', 'Março/2026', 'Abril/2026',
    'Maio/2026', 'Junho/2026', 'Julho/2026', 'Agosto/2026'
]

fee_count = 0
for student in students:
    for month_idx, month in enumerate(months):
        # Data de vencimento
        due_date = date(2026, month_idx + 1, student.due_day)
        
        # Status aleatório
        status = random.choices(
            ['pago', 'pendente', 'atrasado'],
            weights=[60, 30, 10]  # 60% pago, 30% pendente, 10% atrasado
        )[0]
        
        payment_date = None
        if status == 'pago':
            # Pagamento entre 0 e 5 dias após o vencimento
            payment_date = due_date + timedelta(days=random.randint(0, 5))
        
        MonthlyFee.objects.create(
            student=student,
            month=month,
            due_date=due_date,
            value=student.monthly_fee,
            status=status,
            payment_date=payment_date
        )
        fee_count += 1

print(f"✅ {fee_count} mensalidades criadas")

# ============================================================================
# 10. CRIAR EVENTOS DO CALENDÁRIO
# ============================================================================
print("\n📅 Criando eventos do calendário...")

events_data = [
    {'title': 'Reunião de Pais e Mestres', 'date': date(2026, 2, 15), 'time': '19:00', 'type': 'Reunião'},
    {'title': 'Dia do Trabalho', 'date': date(2026, 5, 1), 'type': 'Feriado'},
    {'title': 'Festa Junina', 'date': date(2026, 6, 20), 'time': '14:00', 'type': 'Acadêmico'},
    {'title': 'Recesso Escolar', 'date': date(2026, 7, 15), 'type': 'Feriado'},
    {'title': 'Semana de Provas - 1º Bimestre', 'date': date(2026, 3, 10), 'type': 'Acadêmico'},
    {'title': 'Entrega de Boletins', 'date': date(2026, 3, 25), 'time': '18:00', 'type': 'Reunião'},
    {'title': 'Dia das Crianças', 'date': date(2026, 10, 12), 'type': 'Feriado'},
    {'title': 'Formatura 3º Ano', 'date': date(2026, 12, 15), 'time': '19:00', 'type': 'Acadêmico'},
]

for event_data in events_data:
    Event.objects.create(
        title=event_data['title'],
        date=event_data['date'],
        time=event_data.get('time'),
        type=event_data['type'],
        description=f"Evento: {event_data['title']}"
    )
    print(f"✅ {event_data['title']}")

# ============================================================================
# 11. CRIAR AVISOS
# ============================================================================
print("\n📢 Criando avisos...")

notices_data = [
    {
        'title': 'Bem-vindos ao ano letivo 2026!',
        'message': 'Estamos felizes em recebê-los para mais um ano de aprendizado e crescimento.',
        'audience': 'Todos'
    },
    {
        'title': 'Atenção: Reunião de Pais',
        'message': 'Lembramos que a reunião de pais será no dia 15/02 às 19h. Contamos com a presença de todos!',
        'audience': 'Responsáveis'
    },
    {
        'title': 'Novo sistema de biblioteca',
        'message': 'A partir desta semana, teremos um novo sistema de empréstimo de livros. Consulte a secretaria.',
        'audience': 'Alunos'
    },
    {
        'title': 'Capacitação Docente',
        'message': 'Haverá uma capacitação sobre novas metodologias de ensino no sábado, dia 20/02.',
        'audience': 'Professores'
    },
]

for notice_data in notices_data:
    Notice.objects.create(**notice_data)
    print(f"✅ {notice_data['title']}")

# ============================================================================
# RESUMO FINAL
# ============================================================================
print("\n" + "=" * 60)
print("🎉 POPULAÇÃO DO BANCO CONCLUÍDA COM SUCESSO!")
print("=" * 60)
print(f"\n📊 Resumo:")
print(f"   👥 Usuários: {User.objects.count()}")
print(f"   📚 Disciplinas: {Discipline.objects.count()}")
print(f"   👨‍🏫 Professores: {Teacher.objects.count()}")
print(f"   🏫 Turmas: {Classroom.objects.count()}")
print(f"   📖 Matérias das Turmas: {ClassroomSubject.objects.count()}")
print(f"   👨‍🎓 Alunos: {Student.objects.count()}")
print(f"   📝 Notas: {Grade.objects.count()}")
print(f"   📚 Conteúdos: {LearningContent.objects.count()}")
print(f"   💰 Mensalidades: {MonthlyFee.objects.count()}")
print(f"   📅 Eventos: {Event.objects.count()}")
print(f"   📢 Avisos: {Notice.objects.count()}")
print("\n✅ Banco de dados pronto para uso!")
