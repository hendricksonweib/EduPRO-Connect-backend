from django.db import models

class Discipline(models.Model):
    name = models.CharField(max_length=100, db_index=True)

    def __str__(self):
        return self.name

class Teacher(models.Model):
    STATUS_CHOICES = [
        ('ativo', 'Ativo'),
        ('inativo', 'Inativo'),
    ]

    name = models.CharField(max_length=200)
    registration = models.CharField(max_length=20, unique=True)
    disciplines = models.ManyToManyField(Discipline, blank=True)
    education = models.CharField(max_length=100)
    birth_date = models.DateField(null=True, blank=True)
    cpf = models.CharField(max_length=14, null=True, blank=True)
    rg = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=20)
    admission_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ativo')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    # Bank info
    bank = models.CharField(max_length=100, null=True, blank=True)
    agency = models.CharField(max_length=20, null=True, blank=True)
    account = models.CharField(max_length=20, null=True, blank=True)
    pix = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.name

class Classroom(models.Model):
    STATUS_CHOICES = [
        ('ativa', 'Ativa'),
        ('arquivada', 'Arquivada'),
    ]
    PERIOD_CHOICES = [
        ('Matutino', 'Matutino'),
        ('Vespertino', 'Vespertino'),
        ('Noturno', 'Noturno'),
        ('Integral', 'Integral'),
    ]

    name = models.CharField(max_length=100, db_index=True)
    period = models.CharField(max_length=20, choices=PERIOD_CHOICES)
    year = models.IntegerField()
    responsible_teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='responsible_for')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ativa', db_index=True)

    def __str__(self):
        return f"{self.name} - {self.year}"

class Student(models.Model):
    STATUS_CHOICES = [
        ('ativo', 'Ativo'),
        ('inativo', 'Inativo'),
    ]

    name = models.CharField(max_length=200)
    registration = models.CharField(max_length=20, unique=True)
    classroom = models.ForeignKey(Classroom, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    birth_date = models.DateField(null=True, blank=True)
    rg = models.CharField(max_length=20, null=True, blank=True)
    cpf = models.CharField(max_length=14, null=True, blank=True)
    cep = models.CharField(max_length=10, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    guardian = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    responsible1_name = models.CharField(max_length=200, null=True, blank=True)
    responsible2_name = models.CharField(max_length=200, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ativo')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    monthly_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    due_day = models.IntegerField(default=5)

    def __str__(self):
        return self.name

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    discipline = models.ForeignKey(Discipline, on_delete=models.CASCADE)
    value = models.DecimalField(max_digits=4, decimal_places=2) # 0.00 to 10.00
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.discipline.name}: {self.value}"


# Novo modelo: Matéria associada a uma turma
class ClassroomSubject(models.Model):
    """Matéria vinculada a uma turma específica"""
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='classroom_subjects')
    discipline = models.ForeignKey(Discipline, on_delete=models.CASCADE, related_name='classroom_assignments')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='teaching_assignments')
    workload = models.IntegerField(help_text="Carga horária em horas", default=40)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['classroom', 'discipline']
        verbose_name = 'Matéria da Turma'
        verbose_name_plural = 'Matérias das Turmas'
    
    def __str__(self):
        return f"{self.discipline.name} - {self.classroom.name}"


# Novo modelo: Conteúdo/Material Didático
class LearningContent(models.Model):
    """Conteúdos e materiais didáticos de uma matéria"""
    CONTENT_TYPE_CHOICES = [
        ('pdf', 'PDF'),
        ('video', 'Vídeo'),
        ('link', 'Link Externo'),
        ('text', 'Texto'),
        ('image', 'Imagem'),
        ('other', 'Outro'),
    ]
    
    classroom_subject = models.ForeignKey(ClassroomSubject, on_delete=models.CASCADE, related_name='contents')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPE_CHOICES)
    
    # Para arquivos
    file = models.FileField(upload_to='learning_contents/', null=True, blank=True)
    
    # Para links externos
    external_url = models.URLField(max_length=500, null=True, blank=True)
    
    # Para texto direto
    text_content = models.TextField(null=True, blank=True)
    
    # Metadados
    order = models.IntegerField(default=0, help_text="Ordem de exibição")
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Conteúdo de Aprendizagem'
        verbose_name_plural = 'Conteúdos de Aprendizagem'
    
    def __str__(self):
        return f"{self.title} ({self.classroom_subject.discipline.name})"
