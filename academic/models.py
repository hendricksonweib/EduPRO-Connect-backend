from django.db import models

class Discipline(models.Model):
    name = models.CharField(max_length=100)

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

    name = models.CharField(max_length=100)
    period = models.CharField(max_length=20, choices=PERIOD_CHOICES)
    year = models.IntegerField()
    responsible_teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='responsible_for')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ativa')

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
