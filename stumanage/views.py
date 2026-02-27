
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})




def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})

def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, 'student_detail.html', {'student': student})

from django.shortcuts import render, redirect
from .models import Student, Department  # Make sure Department is imported

def student_create(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST.get('name'),
            student_id=request.POST.get('student_id'),
            year=request.POST.get('year'),
            department_id=request.POST.get('department'),  # Use _id suffix
            semester=request.POST.get('semester')
        )
        return redirect('student_list')
    
    departments = Department.objects.all()
    return render(request, 'student_create.html', {'departments': departments})

def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST.get('name', student.name)
        student.student_id = request.POST.get('student_id', student.student_id)
        student.year = request.POST.get('year', student.year)
        student.department = request.POST.get('department', student.department)
        student.semester = request.POST.get('semester', student.semester)
        student.save()
        return redirect('student_list')
    return render(request, 'student_create.html', {'student': student})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Student


def course_list(request):
    courses = Course.objects.select_related('student').all()
    return render(request, 'course_list.html', {'courses': courses})


def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    return render(request, 'course_detail.html', {'course': course})


def course_create(request):
    students = Student.objects.all()

    if request.method == "POST":
        course_name = request.POST.get('course_name')
        student_id = request.POST.get('student')
        credit_hours = request.POST.get('credit_hours')
        department = request.POST.get('department')
        year = request.POST.get('year')
        semester = request.POST.get('semester')

        student = get_object_or_404(Student, id=student_id)

        Course.objects.create(
            course_name=course_name,
            student=student,
            credit_hours=credit_hours,
            department=department,
            year=year,
            semester=semester
        )
        return redirect('course_list')

    return render(request, 'course_create.html', {'students': students})


def course_update(request, id):
    course = get_object_or_404(Course, id=id)
    students = Student.objects.all()

    if request.method == "POST":
        course.course_name = request.POST.get('course_name', course.course_name)

        student_id = request.POST.get('student')
        if student_id:
            course.student = get_object_or_404(Student, id=student_id)

        course.credit_hours = request.POST.get('credit_hours', course.credit_hours)
        course.department = request.POST.get('department', course.department)
        course.year = request.POST.get('year', course.year)
        course.semester = request.POST.get('semester', course.semester)

        course.save()
        return redirect('course_list')

    return render(request, 'course_create.html', {
        'course': course,
        'students': students
    })


def course_delete(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('course_list')

