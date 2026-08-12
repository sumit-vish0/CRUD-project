from django.shortcuts import render, redirect
from .models import Student
from django.http import HttpResponse

def fetch_all_students(request):

    students = Student.objects.all()

    context = {
        'students' : students
        }
    return render(request , 'display_students.html',context)


def create_student_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        roll_no = request.POST.get('roll_no')
        marks = request.POST.get('marks')
        address = request.POST.get('address')
        course = request.POST.get('course')
        
        Student.objects.create(
            name=name,
            roll_no=roll_no,
            obtained_marks=marks,
            address=address,
            course=course
        )
        return redirect('display')
        
    return render(request, 'create-student.html')



def update_student_view(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        return HttpResponse('''<h1 style="color:red;">Student Id not Found</h1>''')
        
    if request.method == 'POST':
        name = request.POST.get('name')
        roll_no = request.POST.get('roll_no')
        marks = request.POST.get('marks')
        address = request.POST.get('address')
        course = request.POST.get('course')
        
        student.name = name
        student.roll_no = roll_no
        student.obtained_marks = marks
        student.address = address
        student.course = course
        
        student.save()
        return redirect('display')
        
    context = {
        'student': student
    }
    
    return render(request, 'update-student.html', context)

def delete_student_view(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        return HttpResponse('''<h1 style="color:red;">Student Id not Found</h1>''')

    if request.method =='POST':
        student.delete()
        return redirect('display')

    context={
        'student':student

    }
    
    return render(request,'delete-students.html',context)