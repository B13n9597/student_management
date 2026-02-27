"""
URL configuration for studentmanagement project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from stumanage.views import course_list, course_create, course_detail, course_update, course_delete, student_list, student_create, student_detail, student_update, student_delete, home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),

    # STUDENT URLs
    path('students/', student_list, name='student_list'),
    path('students/create/', student_create, name='student_create'),
    path('students/<int:id>/', student_detail, name='student_detail'),
    path('students/update/<int:id>/', student_update, name='student_update'),
    path('students/delete/<int:id>/', student_delete, name='student_delete'),

    # COURSE URLs
    path('courses/', course_list, name='course_list'),
    path('courses/create/', course_create, name='course_create'),
    path('courses/<int:id>/', course_detail, name='course_detail'),
    path('courses/update/<int:id>/', course_update, name='course_update'),
    path('courses/delete/<int:id>/', course_delete, name='course_delete'),
]