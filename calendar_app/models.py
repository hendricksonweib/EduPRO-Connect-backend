from django.db import models

class Event(models.Model):
    TYPE_CHOICES = [
        ('Reunião', 'Reunião'),
        ('Feriado', 'Feriado'),
        ('Acadêmico', 'Acadêmico'),
        ('Outro', 'Outro'),
    ]

    title = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField(null=True, blank=True)
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} ({self.date})"

class Notice(models.Model):
    AUDIENCE_CHOICES = [
        ('Todos', 'Todos'),
        ('Alunos', 'Alunos'),
        ('Professores', 'Professores'),
        ('Responsáveis', 'Responsáveis'),
    ]

    title = models.CharField(max_length=200)
    message = models.TextField()
    date = models.DateField(auto_now_add=True)
    audience = models.CharField(max_length=50, choices=AUDIENCE_CHOICES, default='Todos')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} ({self.date})"
