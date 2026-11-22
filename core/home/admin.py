from django.contrib import admin
from .models import Department, Student, Subject, SubjectMarks


admin.site.register([Department, Student, Subject, SubjectMarks])
