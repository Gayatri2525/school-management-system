from django.shortcuts import render
from .models import Student, Teacher, Course, Attendance, Result


def home(request):
    return render(request, 'schoolapp/home.html')


def students(request):
    data = Student.objects.all()
    return render(request, 'schoolapp/students.html', {'data': data})


def teachers(request):
    data = Teacher.objects.all()
    return render(request, 'schoolapp/teachers.html', {'data': data})


def courses(request):
    data = Course.objects.all()
    return render(request, 'schoolapp/courses.html', {'data': data})


def attendance(request):
    data = Attendance.objects.all()
    return render(request, 'schoolapp/attendance.html', {'data': data})


def result(request):
    data = Result.objects.all()
    return render(request, 'schoolapp/result.html', {'data': data})