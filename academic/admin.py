from django.contrib import admin
from .models import Student, Teacher, Classroom, Discipline, Grade

admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Classroom)
admin.site.register(Discipline)
admin.site.register(Grade)
