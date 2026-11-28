from faker import Faker
import random
from django.db import transaction
from .models import Department, Student, SubjectMarks
# This line brings three model classes from your app’s models.py into seed.py.
# - Department lets the script work with department records.
# - Student lets it create and query student records.
# - SubjectMarks lets it create marks for each student.
fake = Faker()


def create_subject_marks(student, subjects):
    """Description of create_subject_marks
    A function is a reusable set of instructions. Instead of writing the same marks-creation code every time, you put it in one function and call it whenever needed.

    Args:
        student:the student who will receive the marks.
        subjects:the subjects for which marks should be created.

    Returns:random student and subject with subjects marks
    """
    for subject in subjects:
        SubjectMarks.objects.create(
            student=student,
            subject=subject,
            marks=random.randint(30, 100)
        )


def seed_db(n=10):
    """Description of seed_db
In your seed_db() function, Django creates a student and then creates marks for that student. If an error happens during the batch, atomic() prevents the database from keeping only part of that batch.
A batch means a group of records processed together.
Remember: transaction is the tool; transaction.atomic() starts the safe transaction block.
    Args:
        n:create 10 students

    Returns:put 10 student in the database 
    """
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
