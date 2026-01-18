from django.db import models
from academic.models import Student

class MonthlyFee(models.Model):
    STATUS_CHOICES = [
        ('pago', 'Pago'),
        ('atrasado', 'Em Atraso'),
        ('pendente', 'Pendente'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='financial_history')
    month = models.CharField(max_length=50) # Ex: "Dezembro/2025" or DateField
    due_date = models.DateField()
    value = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    payment_date = models.DateField(null=True, blank=True)
    proof_of_payment = models.FileField(upload_to='proofs/', null=True, blank=True)

    def __str__(self):
        return f"{self.student.name} - {self.month}"
