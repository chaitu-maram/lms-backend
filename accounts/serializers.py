"""from rest_framework import serializers
from .models import SuperAdmin, Admin, Trainer, Trainee

from .views import generate_unique_user_code, generate_otp, send_otp_email  # Ensure these are imported

class SuperAdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = SuperAdmin
        fields = ['id', 'first_name', 'user_code', 'last_name', 'email', 'password',
                  'is_active', 'date_joined', 'last_login']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user_code = generate_unique_user_code('SA')
        otp = generate_otp()

        user = SuperAdmin(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp
        )
        user.set_password(password)
        user.save()
        send_otp_email(user.email, otp, 'super_admin')
        return user


class AdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Admin
        fields = ['id', 'first_name', 'last_name', 'email', 'password', 'institute_name',
                  'logo_path', 'cover_image_path', 'contact_number', 'address',
                  'is_active', 'date_joined', 'last_login', 'user_code']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user_code = generate_unique_user_code('AD')
        otp = generate_otp()

        user = Admin(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp
        )
        user.set_password(password)
        user.save()
        send_otp_email(user.email, otp, 'admin')
        return user


class TrainerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Trainer
        fields = ['id', 'first_name', 'user_code', 'last_name', 'email', 'password', 'expertise_area',
                  'qualifications', 'bio', 'profile_image', 'admin',
                  'is_active', 'date_joined', 'last_login']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user_code = generate_unique_user_code('TR')
        otp = generate_otp()

        user = Trainer(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp
        )
        user.set_password(password)
        user.save()
        send_otp_email(user.email, otp, 'trainer')
        return user


class TraineeSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Trainee
        fields = ['id', 'first_name', 'last_name', 'email', 'password', 'date_of_birth',
                  'contact_number', 'user_code', 'profile_image', 'admin', 'trainer',
                  'is_active', 'date_joined', 'last_login']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user_code = generate_unique_user_code('TN')
        otp = generate_otp()

        user = Trainee(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp
        )
        user.set_password(password)
        user.save()
        send_otp_email(user.email, otp, 'trainee')
        return user
"""

"""from rest_framework import serializers
from .models import SuperAdmin, Admin, Trainer, Trainee
from .utils import generate_unique_user_code, generate_otp, send_otp_email, upload_to_s3

class SuperAdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    user_code = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)

    class Meta:
        model = SuperAdmin
        fields = ['id', 'first_name', 'user_code', 'last_name', 'email', 'password',
                  'is_active', 'date_joined', 'last_login']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user_code = generate_unique_user_code('SA')
        otp = generate_otp()

        user = SuperAdmin(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp
        )
        user.set_password(password)
        user.save()
        send_otp_email(user.email, otp, 'super_admin')
        return user


class AdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    logo_path = serializers.ImageField(required=False, allow_null=True)
    cover_image_path = serializers.ImageField(required=False, allow_null=True)
    user_code = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Admin
        fields = ['id', 'first_name', 'last_name', 'email', 'password', 'institute_name',
                  'logo_path', 'cover_image_path', 'contact_number', 'address',
                  'is_active', 'date_joined', 'last_login', 'user_code']

    def create(self, validated_data):
        password = validated_data.pop('password')

        logo_file = validated_data.get('logo_path', None)
        cover_file = validated_data.get('cover_image_path', None)

        user_code = generate_unique_user_code('AD')
        otp = generate_otp()

        if logo_file:
            logo_url = upload_to_s3(logo_file, 'admin/logo')
            validated_data['logo_path'] = logo_url

        if cover_file:
            cover_url = upload_to_s3(cover_file, 'admin/cover')
            validated_data['cover_image_path'] = cover_url

        user = Admin(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp
        )
        user.set_password(password)
        user.save()
        send_otp_email(user.email, otp, 'admin')
        return user


class TrainerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    profile_image = serializers.ImageField(required=False, allow_null=True)
    user_code = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Trainer
        fields = ['id', 'first_name', 'user_code', 'last_name', 'email', 'password', 'expertise_area',
                  'qualifications', 'bio', 'profile_image', 'admin',
                  'is_active', 'date_joined', 'last_login']

    def create(self, validated_data):
        password = validated_data.pop('password')

        profile_file = validated_data.get('profile_image', None)

        user_code = generate_unique_user_code('TR')
        otp = generate_otp()

        if profile_file:
            profile_url = upload_to_s3(profile_file, 'trainer/profile')
            validated_data['profile_image'] = profile_url

        user = Trainer(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp
        )
        user.set_password(password)
        user.save()
        send_otp_email(user.email, otp, 'trainer')
        return user


class TraineeSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    profile_image = serializers.ImageField(required=False, allow_null=True)
    user_code = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Trainee
        fields = ['id', 'first_name', 'last_name', 'email', 'password', 'date_of_birth',
                  'contact_number', 'user_code', 'profile_image', 'admin', 'trainer',
                  'is_active', 'date_joined', 'last_login']

    def create(self, validated_data):
        password = validated_data.pop('password')

        profile_file = validated_data.get('profile_image', None)

        user_code = generate_unique_user_code('TN')
        otp = generate_otp()

        if profile_file:
            profile_url = upload_to_s3(profile_file, 'trainee/profile')
            validated_data['profile_image'] = profile_url

        user = Trainee(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp
        )
        user.set_password(password)
        user.save()
        send_otp_email(user.email, otp, 'trainee')
        return user
work"""

# from django.utils import timezone
# from rest_framework import serializers
# from .models import SuperAdmin, Admin, Trainer, Trainee
# from .utils import generate_unique_user_code, generate_otp, send_otp_email, upload_to_s3


# class SuperAdminSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)
#     user_code = serializers.CharField(read_only=True)
#     is_active = serializers.BooleanField(read_only=True)
#     date_joined = serializers.DateTimeField(read_only=True)
#     last_login = serializers.DateTimeField(read_only=True)

#     class Meta:
#         model = SuperAdmin
#         fields = ['id', 'first_name', 'user_code', 'last_name', 'email', 'password',
#                   'is_active', 'date_joined', 'last_login']

#     def create(self, validated_data):
#         password = validated_data.pop('password')
#         user_code = generate_unique_user_code('SA')
#         otp = generate_otp()
#         otp_sent_at = timezone.now()

#         user = SuperAdmin(
#             **validated_data,
#             user_code=user_code,
#             is_active=False,
#             otp=otp,
#             otp_sent_at=otp_sent_at
#         )
#         user.set_password(password)
#         user.save()
#         send_otp_email(user.email, otp, 'super_admin')
#         return user


# class AdminSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)
#     logo_path = serializers.ImageField(required=False, allow_null=True)
#     cover_image_path = serializers.ImageField(required=False, allow_null=True)
#     user_code = serializers.CharField(read_only=True)
#     is_active = serializers.BooleanField(read_only=True)
#     date_joined = serializers.DateTimeField(read_only=True)
#     last_login = serializers.DateTimeField(read_only=True)

#     class Meta:
#         model = Admin
#         fields = ['id', 'first_name', 'last_name', 'email', 'password', 'institute_name',
#                   'logo_path', 'cover_image_path', 'contact_number', 'address',
#                   'is_active', 'date_joined', 'last_login', 'user_code']

#     def create(self, validated_data):
#         password = validated_data.pop('password')
#         logo_file = validated_data.get('logo_path', None)
#         cover_file = validated_data.get('cover_image_path', None)

#         user_code = generate_unique_user_code('AD')
#         otp = generate_otp()
#         otp_sent_at = timezone.now()

#         if logo_file:
#             validated_data['logo_path'] = upload_to_s3(logo_file, 'admin/logo')

#         if cover_file:
#             validated_data['cover_image_path'] = upload_to_s3(cover_file, 'admin/cover')

#         user = Admin(
#             **validated_data,
#             user_code=user_code,
#             is_active=False,
#             otp=otp,
#             otp_sent_at=otp_sent_at
#         )
#         user.set_password(password)
#         user.save()
#         send_otp_email(user.email, otp, 'admin')
#         return user


# class TrainerSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)
#     profile_image = serializers.ImageField(required=False, allow_null=True)
#     user_code = serializers.CharField(read_only=True)
#     is_active = serializers.BooleanField(read_only=True)
#     date_joined = serializers.DateTimeField(read_only=True)
#     last_login = serializers.DateTimeField(read_only=True)

#     class Meta:
#         model = Trainer
#         fields = ['id', 'first_name', 'user_code', 'last_name', 'email', 'password', 'expertise_area',
#                   'qualifications', 'bio', 'profile_image', 'admin',
#                   'is_active', 'date_joined', 'last_login']

#     def create(self, validated_data):
#         password = validated_data.pop('password')
#         profile_file = validated_data.get('profile_image', None)

#         user_code = generate_unique_user_code('TR')
#         otp = generate_otp()
#         otp_sent_at = timezone.now()

#         if profile_file:
#             validated_data['profile_image'] = upload_to_s3(profile_file, 'trainer/profile')

#         user = Trainer(
#             **validated_data,
#             user_code=user_code,
#             is_active=False,
#             otp=otp,
#             otp_sent_at=otp_sent_at
#         )
#         user.set_password(password)
#         user.save()
#         send_otp_email(user.email, otp, 'trainer')
#         return user


# class TraineeSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)
#     profile_image = serializers.ImageField(required=False, allow_null=True)
#     user_code = serializers.CharField(read_only=True)
#     is_active = serializers.BooleanField(read_only=True)
#     date_joined = serializers.DateTimeField(read_only=True)
#     last_login = serializers.DateTimeField(read_only=True)

#     class Meta:
#         model = Trainee
#         fields = ['id', 'first_name', 'last_name', 'email', 'password', 'date_of_birth',
#                   'contact_number', 'user_code', 'profile_image', 'admin', 'trainer',
#                   'is_active', 'date_joined', 'last_login']

#     def create(self, validated_data):
#         password = validated_data.pop('password')
#         profile_file = validated_data.get('profile_image', None)

#         user_code = generate_unique_user_code('TN')
#         otp = generate_otp()
#         otp_sent_at = timezone.now()

#         if profile_file:
#             validated_data['profile_image'] = upload_to_s3(profile_file, 'trainee/profile')

#         user = Trainee(
#             **validated_data,
#             user_code=user_code,
#             is_active=False,
#             otp=otp,
#             otp_sent_at=otp_sent_at
#         )
#         user.set_password(password)
#         user.save()
#         send_otp_email(user.email, otp, 'trainee')
#         return user



# from rest_framework import serializers
# from .models import Admin, Trainer, Trainee

# class AdminSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Admin
#         fields = '__all__'


# class TrainerSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Trainer
#         fields = '__all__'


# class TraineeSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Trainee
#         fields = '__all__'





# from rest_framework import serializers
# from .models import Course
# from accounts.models import Trainer   # adjust path if Trainer is in a different app

# class CourseSerializer(serializers.ModelSerializer):
#     trainer_name = serializers.CharField(source="trainer.first_name", read_only=True)
#     trainer_email = serializers.CharField(source="trainer.email", read_only=True)

#     class Meta:
#         model = Course
#         fields = ['id', 'course_id', 'course_name', 'course_description', 'trainer', 'trainer_name', 'trainer_email']



from django.utils import timezone
from rest_framework import serializers
from .models import SuperAdmin, Admin, Trainer, Trainee, Course
from .utils import generate_unique_user_code, generate_otp, send_otp_email, upload_to_s3


# ================= SUPER ADMIN =================
class SuperAdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    user_code = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)

    class Meta:
        model = SuperAdmin
        fields = [
            'id', 'first_name', 'last_name', 'email', 'password',
            'user_code', 'is_active', 'date_joined', 'last_login'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')
        user_code = generate_unique_user_code('SA')
        otp = generate_otp()

        user = SuperAdmin(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp,
            otp_sent_at=timezone.now()
        )
        user.set_password(password)
        user.save()

        send_otp_email(user.email, otp, 'super_admin')
        return user


# ================= ADMIN =================
class AdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    logo_path = serializers.ImageField(required=False, allow_null=True)
    cover_image_path = serializers.ImageField(required=False, allow_null=True)

    user_code = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Admin
        fields = [
            'id', 'first_name', 'last_name', 'email', 'password',
            'institute_name', 'logo_path', 'cover_image_path',
            'contact_number', 'address',
            'user_code', 'is_active', 'date_joined', 'last_login'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')
        logo_file = validated_data.get('logo_path')
        cover_file = validated_data.get('cover_image_path')

        if logo_file:
            validated_data['logo_path'] = upload_to_s3(logo_file, 'admin/logo')

        if cover_file:
            validated_data['cover_image_path'] = upload_to_s3(cover_file, 'admin/cover')

        user_code = generate_unique_user_code('AD')
        otp = generate_otp()

        user = Admin(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp,
            otp_sent_at=timezone.now()
        )
        user.set_password(password)
        user.save()

        # send_otp_email(user.email, otp, 'admin')
        return user


# ================= TRAINER =================
# class TrainerSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)
#     profile_image = serializers.ImageField(required=False, allow_null=True)

#     user_code = serializers.CharField(read_only=True)
#     is_active = serializers.BooleanField(read_only=True)
#     date_joined = serializers.DateTimeField(read_only=True)
#     last_login = serializers.DateTimeField(read_only=True)

#     class Meta:
#         model = Trainer
#         fields = [
#             'id', 'first_name', 'last_name', 'email', 'password',
#             'expertise_area', 'qualifications', 'bio',
#             'profile_image', 'admin','contact_number',
#             'user_code', 'is_active', 'date_joined', 'last_login'
#         ]

#     def create(self, validated_data):
#         password = validated_data.pop('password')
#         profile_file = validated_data.get('profile_image')

#         if profile_file:
#             validated_data['profile_image'] = upload_to_s3(profile_file, 'trainer/profile')

#         user_code = generate_unique_user_code('TR')
#         otp = generate_otp()

#         user = Trainer(
#             **validated_data,
#             user_code=user_code,
#             is_active=False,
#             otp=otp,
#             otp_sent_at=timezone.now()
#         )
#         user.set_password(password)
#         user.save()

#         # send_otp_email(user.email, otp, 'trainer')
#         return user


# # ================= TRAINEE =================
# class TraineeSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)
#     profile_image = serializers.ImageField(required=False, allow_null=True)

#     user_code = serializers.CharField(read_only=True)
#     is_active = serializers.BooleanField(read_only=True)
#     date_joined = serializers.DateTimeField(read_only=True)
#     last_login = serializers.DateTimeField(read_only=True)

#     class Meta:
#         model = Trainee
#         fields = [
#             'id', 'first_name', 'last_name', 'email', 'password',
#             'date_of_birth', 'contact_number',
#             'profile_image', 'admin', 'trainer',
#             'user_code', 'is_active', 'date_joined', 'last_login'
#         ]

#     def create(self, validated_data):
#         password = validated_data.pop('password')
#         profile_file = validated_data.get('profile_image')

#         if profile_file:
#             validated_data['profile_image'] = upload_to_s3(profile_file, 'trainee/profile')

#         user_code = generate_unique_user_code('TN')
#         otp = generate_otp()

#         user = Trainee(
#             **validated_data,
#             user_code=user_code,
#             is_active=False,
#             otp=otp,
#             otp_sent_at=timezone.now()
#         )
#         user.set_password(password)
#         user.save()

#         # send_otp_email(user.email, otp, 'trainee')
#         return user




class TrainerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    profile_image = serializers.ImageField(required=False, allow_null=True)

    user_code = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Trainer
        fields = [
            'id', 'first_name', 'last_name', 'email', 'password',
            'expertise_area', 'qualifications', 'bio',
            'profile_image', 'admin', 'contact_number',
            'user_code', 'is_active', 'date_joined', 'last_login'
        ]

    # -------- CREATE --------
    def create(self, validated_data):
        password = validated_data.pop('password')
        profile_file = validated_data.get('profile_image')

        if profile_file:
            validated_data['profile_image'] = upload_to_s3(profile_file, 'trainer/profile')

        user_code = generate_unique_user_code('TR')
        otp = generate_otp()

        user = Trainer(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp,
            otp_sent_at=timezone.now()
        )
        user.set_password(password)
        user.save()

        return user

    # -------- UPDATE --------
    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        profile_file = validated_data.pop('profile_image', None)

        # Update normal fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # Update password ONLY if provided
        if password:
            instance.set_password(password)

        # Upload new image ONLY if provided
        if profile_file:
            instance.profile_image = upload_to_s3(profile_file, 'trainer/profile')

        instance.save()
        return instance



class TraineeSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    profile_image = serializers.ImageField(required=False, allow_null=True)

    user_code = serializers.CharField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Trainee
        fields = [
            'id', 'first_name', 'last_name', 'email', 'password',
            'date_of_birth', 'contact_number',
            'profile_image', 'admin', 'trainer',
            'user_code', 'is_active', 'date_joined', 'last_login'
        ]

    # -------- CREATE --------
    def create(self, validated_data):
        password = validated_data.pop('password')
        profile_file = validated_data.get('profile_image')

        if profile_file:
            validated_data['profile_image'] = upload_to_s3(profile_file, 'trainee/profile')

        user_code = generate_unique_user_code('TN')
        otp = generate_otp()

        user = Trainee(
            **validated_data,
            user_code=user_code,
            is_active=False,
            otp=otp,
            otp_sent_at=timezone.now()
        )
        user.set_password(password)
        user.save()

        return user

    # -------- UPDATE --------
    # def update(self, instance, validated_data):
    #     password = validated_data.pop('password', None)
    #     profile_file = validated_data.pop('profile_image', None)

    #     for attr, value in validated_data.items():
    #         setattr(instance, attr, value)

    #     if password:
    #         instance.set_password(password)

    #     if profile_file:
    #         instance.profile_image = upload_to_s3(profile_file, 'trainee/profile')

    #     instance.save()
    #     return instance

    # -------- UPDATE --------
def update(self, instance, validated_data):
    password = validated_data.pop('password', None)
    profile_file = validated_data.pop('profile_image', None)

    # ✅ Handle normal field updates safely (PATCH support)
    instance.first_name = validated_data.get('first_name', instance.first_name)
    instance.last_name = validated_data.get('last_name', instance.last_name)
    instance.email = validated_data.get('email', instance.email)
    instance.date_of_birth = validated_data.get('date_of_birth', instance.date_of_birth)
    instance.contact_number = validated_data.get('contact_number', instance.contact_number)
    instance.admin = validated_data.get('admin', instance.admin)
    instance.trainer = validated_data.get('trainer', instance.trainer)

    # ✅ Update password only if provided
    if password:
        instance.set_password(password)

    # ✅ Upload new profile image only if provided
    if profile_file:
        instance.profile_image = upload_to_s3(profile_file, 'trainee/profile')

    instance.save()
    return instance





# ================= COURSE =================
class CourseSerializer(serializers.ModelSerializer):
    trainer_name = serializers.CharField(source="trainer.first_name", read_only=True)
    trainer_email = serializers.CharField(source="trainer.email", read_only=True)

    class Meta:
        model = Course
        fields = [
            'id', 'course_id', 'course_name',
            'course_description', 'trainer',
            'trainer_name', 'trainer_email'
        ]



from rest_framework import serializers
from .models import Batch

class BatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Batch
        fields = '__all__'
