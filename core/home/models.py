
from django.db import models


class Department(models.Model):
    department_name = models.CharField(max_length=100)

    def __str__(self):
        return self.department_name

    class Meta:
        ordering = ["department_name"]


class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="students"
    )

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["name"]


class Subject(models.Model):
    subject_name = models.CharField(max_length=100)

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="subjects"
    )

    def __str__(self):
        return self.subject_name

    class Meta:
        ordering = ["subject_name"]


class SubjectMarks(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="subject_marks"
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="student_marks"
    )

    marks = models.IntegerField()

    def __str__(self):
        return f"{self.student.name} - {self.subject.subject_name}"

    class Meta:
        unique_together = ["student", "subject"]
