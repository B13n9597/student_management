from django.db import models

# Create your models here.

class Department(models.Model):
    department=models.CharField( max_length=50)
    def __str__(self):
        return self.department

class Student(models.Model):
    name = models.CharField(max_length=200)
    student_id = models.CharField(max_length=50, unique=True)
    year = models.CharField(max_length=20)
    department =models.ForeignKey(Department,on_delete=models.CASCADE)
    semester = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.student_id})"
    
class Course(models.Model):
    course_name = models.CharField( max_length=100)
    course_id=models.CharField( max_length=50, unique=True)
    credit_hours=models.IntegerField((""))
    department=models.CharField( max_length=50)
    year = models.CharField(max_length=20)
    semester = models.CharField(max_length=20)
    
    
    def __str__(self):
        return self.course_name


    
    