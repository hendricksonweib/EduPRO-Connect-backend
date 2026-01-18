from rest_framework import serializers
from .models import MonthlyFee
from academic.serializers import StudentSerializer

class MonthlyFeeSerializer(serializers.ModelSerializer):
    student_name = serializers.ReadOnlyField(source='student.name')
    student_registration = serializers.ReadOnlyField(source='student.registration')
    student_class = serializers.ReadOnlyField(source='student.classroom.name')

    class Meta:
        model = MonthlyFee
        fields = '__all__'
