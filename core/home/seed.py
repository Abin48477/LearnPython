
from faker import Faker
import random
from django.db import transaction

from .models import Department, Student, SubjectMarks

fake = Faker()


def create_subject_marks(student, subjects):
    for subject in subjects:
        SubjectMarks.objects.create(
            student=student,
            subject=subject,
            marks=random.randint(30, 100)
        )


def seed_db(n=10):
    departments = list(Department.objects.all())

    if not departments:
        print("Please create departments first.")
        return

    if n < 0:
        raise ValueError("n must be zero or greater")

    with transaction.atomic():
        for _ in range(n):
            department = random.choice(departments)

            while True:
                student_id = f"STU-{random.randint(100000, 999999)}"
                if not Student.objects.filter(student_id=student_id).exists():
                    break

            student = Student.objects.create(
                student_id=student_id,
                name=fake.name(),
                email=fake.unique.email(),
                age=random.randint(18, 30),
                department=department
            )

            subjects = list(department.subjects.all())
            create_subject_marks(student, subjects)

    print(f"Successfully created {n} students!")
