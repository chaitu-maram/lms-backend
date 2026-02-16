import uuid
from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone


def generate_prefixed_id(model, prefix):
    last = model.objects.order_by('-id').first()

    if last:
        last_num = int(last.id.replace(prefix, ""))
        new_num = last_num + 1
    else:
        new_num = 1

    return f"{prefix}{new_num:04d}"


class SuperAdmin(models.Model):
    # id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id = models.CharField(primary_key=True, max_length=6, editable=False)

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    otp_sent_at = models.DateTimeField(null=True, blank=True)
    email = models.EmailField(unique=True)
    password_hash = models.TextField()
    is_active = models.BooleanField(default=False)
    otp = models.CharField(max_length=6, blank=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)
    user_code = models.CharField(max_length=8, unique=True, null=True, blank=True)
    def set_password(self, raw_password):
        self.password_hash = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password_hash)

    def __str__(self):
        return f"SuperAdmin: {self.first_name} {self.last_name} ({self.email})"
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = generate_prefixed_id(SuperAdmin, "SA")
        super().save(*args, **kwargs)



class Admin(models.Model):
    # id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id = models.CharField(primary_key=True, max_length=6, editable=False)

    first_name = models.CharField(max_length=50)
    otp_sent_at = models.DateTimeField(null=True, blank=True)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    password_hash = models.TextField()
    otp = models.CharField(max_length=6, blank=True)
    institute_name = models.CharField(max_length=100)
    logo_path = models.TextField(null=True, blank=True)
    cover_image_path = models.TextField(null=True, blank=True)
    contact_number = models.CharField(max_length=10, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)
    user_code = models.CharField(max_length=8, unique=True, null=True, blank=True)

    def set_password(self, raw_password):
        self.password_hash = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password_hash)

    def __str__(self):
        return f"Admin: {self.first_name} {self.last_name} ({self.email})"
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = generate_prefixed_id(Admin, "AD")
        super().save(*args, **kwargs)

class Trainer(models.Model):
    # id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id = models.CharField(primary_key=True, max_length=6, editable=False)

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    otp_sent_at = models.DateTimeField(null=True, blank=True)
    email = models.EmailField(unique=True)
    password_hash = models.TextField()
    contact_number = models.CharField(max_length=10, null=True, blank=True)
    otp = models.CharField(max_length=6, blank=True)
    expertise_area = models.CharField(max_length=100, null=True, blank=True)
    qualifications = models.TextField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    profile_image = models.TextField(null=True, blank=True)
    admin = models.ForeignKey(Admin, on_delete=models.SET_NULL, null=True, blank=True, related_name='trainers')
    is_active = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)
    user_code = models.CharField(max_length=8, unique=True, null=True, blank=True)

    def set_password(self, raw_password):
        self.password_hash = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password_hash)

    def __str__(self):
        return f"Trainer: {self.first_name} {self.last_name} ({self.email})"
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = generate_prefixed_id(Trainer, "TA")
        super().save(*args, **kwargs)

class Trainee(models.Model):
    # id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id = models.CharField(primary_key=True, max_length=6, editable=False)

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    otp = models.CharField(max_length=6, blank=True)
    otp_sent_at = models.DateTimeField(null=True, blank=True)
    password_hash = models.TextField()
    date_of_birth = models.DateField(null=True, blank=True)
    contact_number = models.CharField(max_length=10, null=True, blank=True)
    profile_image = models.TextField(null=True, blank=True)
    admin = models.ForeignKey(Admin, on_delete=models.SET_NULL, null=True, blank=True, related_name='trainees')
    trainer = models.ForeignKey(Trainer, on_delete=models.SET_NULL, null=True, blank=True, related_name='trainees')
    is_active = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)
    user_code = models.CharField(max_length=8, unique=True, null=True, blank=True)

    def set_password(self, raw_password):
        self.password_hash = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password_hash)

    def __str__(self):
        return f"Trainee: {self.first_name} {self.last_name} ({self.email})"
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = generate_prefixed_id(Trainee, "TE")
        super().save(*args, **kwargs)



class Course(models.Model):
    course_id = models.CharField(max_length=10, unique=True, blank=True)  # will be auto-set
    course_name = models.CharField(max_length=200)
    course_description = models.TextField()
    trainer = models.ForeignKey(
        'Trainer', on_delete=models.CASCADE, related_name='courses'
    )

    def save(self, *args, **kwargs):
        if not self.course_id:
            last_course = Course.objects.order_by('-id').first()
            if last_course and last_course.course_id.startswith("C"):
                last_number = int(last_course.course_id[1:])
                self.course_id = f"C{last_number + 1}"
            else:
                self.course_id = "C101"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.course_id} - {self.course_name}"



# from django.db import models


# class Batch(models.Model):
#     batch_id = models.CharField(max_length=20, primary_key=True)  # manual ID
#     batch_name = models.CharField(max_length=200)
#     description = models.TextField(blank=True, null=True)
#     start_date = models.DateField()
#     end_date = models.DateField()
#     status = models.CharField(max_length=50)

#     def __str__(self):
#         return self.batch_name



from django.db import models
import uuid


class Batch(models.Model):
    batch_id = models.CharField(
        max_length=20,
        primary_key=True,
        editable=False
    )  # Auto-generated ID

    batch_name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=50)

    def save(self, *args, **kwargs):
        # Auto-create batch_id if not provided
        if not self.batch_id:
            unique_code = uuid.uuid4().hex[:4].upper()
            self.batch_id = f"BA {unique_code}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.batch_name} ({self.batch_id})"
