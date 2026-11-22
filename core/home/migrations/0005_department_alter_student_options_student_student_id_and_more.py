from django.db import migrations, models
import django.db.models.deletion


def populate_existing_students(apps, schema_editor):
    Department = apps.get_model("home", "Department")
    Student = apps.get_model("home", "Student")

    department, _ = Department.objects.get_or_create(department_name="General")
    for index, student in enumerate(Student.objects.all(), start=1):
        student.department = department
        student.student_id = f"STU-{index:06d}"
        student.save(update_fields=["department", "student_id"])


class Migration(migrations.Migration):

    dependencies = [
        ("home", "0004_delete_car_remove_student_address_and_more"),
    ]

    operations = [
        migrations.CreateModel(
            name="Department",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("department_name", models.CharField(max_length=100)),
            ],
            options={"ordering": ["department_name"]},
        ),
        migrations.AlterModelOptions(
            name="student",
            options={"ordering": ["name"]},
        ),
        migrations.AddField(
            model_name="student",
            name="student_id",
            field=models.CharField(max_length=20, null=True, unique=True),
        ),
        migrations.AddField(
            model_name="student",
            name="department",
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="students",
                to="home.department",
            ),
        ),
        migrations.RunPython(populate_existing_students, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="student",
            name="student_id",
            field=models.CharField(max_length=20, unique=True),
        ),
        migrations.AlterField(
            model_name="student",
            name="department",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="students",
                to="home.department",
            ),
        ),
        migrations.AlterField(
            model_name="student",
            name="email",
            field=models.EmailField(max_length=254, unique=True),
        ),
        migrations.CreateModel(
            name="Subject",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("subject_name", models.CharField(max_length=100)),
                ("department", models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name="subjects",
                    to="home.department",
                )),
            ],
            options={"ordering": ["subject_name"]},
        ),
        migrations.CreateModel(
            name="SubjectMarks",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("marks", models.IntegerField()),
                ("student", models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name="subject_marks",
                    to="home.student",
                )),
                ("subject", models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name="student_marks",
                    to="home.subject",
                )),
            ],
            options={"unique_together": {("student", "subject")}},
        ),
    ]
