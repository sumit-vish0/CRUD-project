from django.contrib import admin
from .models import Student
# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ['id','name','roll_no','obtained_marks','address','created_at','course']
    ordering=['obtained_marks']

admin.site.register(Student,StudentAdmin)