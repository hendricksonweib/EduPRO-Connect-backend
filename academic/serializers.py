from rest_framework import serializers
from .models import Student, Teacher, Classroom, Discipline, Grade

class DisciplineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discipline
        fields = '__all__'

class TeacherSerializer(serializers.ModelSerializer):
    disciplines = DisciplineSerializer(many=True, read_only=True)
    discipline_ids = serializers.PrimaryKeyRelatedField(
        queryset=Discipline.objects.all(), source='disciplines', write_only=True, many=True
    )

    class Meta:
        model = Teacher
        fields = '__all__'

class ClassroomSerializer(serializers.ModelSerializer):
    responsible_teacher_name = serializers.ReadOnlyField(source='responsible_teacher.name')
    total_students = serializers.IntegerField(source='students.count', read_only=True)
    total_disciplines = serializers.SerializerMethodField()
    student_ids = serializers.PrimaryKeyRelatedField(
        queryset=Student.objects.all(), source='students', many=True, required=False, write_only=True
    )

    class Meta:
        model = Classroom
        fields = '__all__'
    
    def get_total_disciplines(self, obj):
        if obj.responsible_teacher:
            return obj.responsible_teacher.disciplines.count()
        return 0

    def create(self, validated_data):
        students = validated_data.pop('students', [])
        classroom = Classroom.objects.create(**validated_data)
        for student in students:
            student.classroom = classroom
            student.save()
        return classroom

    def update(self, instance, validated_data):
        students = validated_data.pop('students', None)
        instance = super().update(instance, validated_data)
        
        if students is not None:
            # Remove students no longer in the list
            Student.objects.filter(classroom=instance).exclude(id__in=[s.id for s in students]).update(classroom=None)
            # Add/Update students in the list
            for student in students:
                student.classroom = instance
                student.save()
        
        return instance

class StudentSerializer(serializers.ModelSerializer):
    classroom_name = serializers.ReadOnlyField(source='classroom.name')

    class Meta:
        model = Student
        fields = '__all__'

class GradeSerializer(serializers.ModelSerializer):
    student_name = serializers.ReadOnlyField(source='student.name')
    discipline_name = serializers.ReadOnlyField(source='discipline.name')

    class Meta:
        model = Grade
        fields = '__all__'
