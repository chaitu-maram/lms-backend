import random
from django.db.models import Q
from django.conf import settings
def generate_unique_user_code(prefix):
    from .models import SuperAdmin, Admin, Trainer, Trainee

    while True:
        code = prefix + ''.join(random.choices('0123456789', k=6))

        # Check uniqueness across all user_code fields in all tables
        exists = (
            SuperAdmin.objects.filter(user_code=code).exists() or
            Admin.objects.filter(user_code=code).exists() or
            Trainer.objects.filter(user_code=code).exists() or
            Trainee.objects.filter(user_code=code).exists()
        )
        if not exists:
            return code
from django.core.mail import send_mail
import random

def generate_otp():
    return ''.join(random.choices('0123456789', k=6))


from django.core.mail import send_mail
from django.conf import settings

def send_otp_email(email, otp, role, email_type='activation'):
    if email_type == 'activation':
        subject = 'Account Activation OTP - LMS Portal'
        role_messages = {
            'super_admin': f"""
Dear Super Admin,

Welcome to the LMS system. To activate your account, please use the following One-Time Password (OTP):

OTP: {otp}

Ensure this code is used within the next 10 minutes.

Thank you,
LMS Support Team
            """,
            'admin': f"""
Dear Admin,

You’ve successfully registered to the LMS platform. Please activate your account using the OTP below:

OTP: {otp}

This code is valid for 10 minutes.

Warm regards,
LMS Support Team
            """,
            'trainer': f"""
Dear Trainer,

Thanks for joining the LMS platform. Please confirm your email with this OTP:

OTP: {otp}

Complete your activation within 10 minutes.

Best,
LMS Support Team
            """,
            'trainee': f"""
Dear Trainee,

Welcome aboard! Use the OTP below to activate your LMS account:

OTP: {otp}

Note: This code will expire in 10 minutes.

Cheers,
LMS Support Team
            """
        }
    elif email_type == 'forgot_password':
        subject = 'Password Reset OTP - LMS Portal'
        role_messages = {
            'super_admin': f"""
Dear Super Admin,

We received a request to reset your LMS account password. Please use the OTP below to proceed:

OTP: {otp}

This code will expire in 10 minutes.

If you did not request this, please ignore this email.

Thank you,
LMS Support Team
            """,
            'admin': f"""
Dear Admin,

To reset your LMS platform password, please use the following OTP:

OTP: {otp}

This code is valid for 10 minutes.

If you didn't request a password reset, please disregard this message.

Warm regards,
LMS Support Team
            """,
            'trainer': f"""
Dear Trainer,

A password reset was requested for your LMS account. Use this OTP to reset your password:

OTP: {otp}

The code expires in 10 minutes.

If this wasn't you, please ignore this email.

Best,
LMS Support Team
            """,
            'trainee': f"""
Dear Trainee,

You requested a password reset for your LMS account. Here is your OTP:

OTP: {otp}

This OTP expires in 10 minutes.

If you did not initiate this request, please disregard this email.

Cheers,
LMS Support Team
            """
        }
    else:
        subject = 'Your OTP - LMS Portal'
        role_messages = {
            role: f"Your OTP is: {otp}"
        }

    message = role_messages.get(role, f"Your OTP is: {otp}")

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=False,
    )


import boto3
from django.conf import settings
import uuid

def upload_to_s3(file, folder_name):
    s3 = boto3.client(
        's3',
        aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
        region_name=settings.AWS_S3_REGION_NAME
    )

    file_extension = file.name.split('.')[-1]
    unique_filename = f"{folder_name}/{uuid.uuid4()}.{file_extension}"

    s3.upload_fileobj(
        file,
        settings.AWS_STORAGE_BUCKET_NAME,
        unique_filename,
        ExtraArgs={'ContentType': file.content_type}
    )

    return f"https://{settings.AWS_S3_CUSTOM_DOMAIN}/{unique_filename}"
import string
from django.core.cache import cache

def generate_temp_token(length=32):
    import random
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))

def save_token_to_cache(token, email, timeout=300):  # 5 minutes cache
    cache.set(token, email, timeout)

def get_email_from_token(token):
    return cache.get(token)
