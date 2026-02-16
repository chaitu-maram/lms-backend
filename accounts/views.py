"""from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from django.db.models import Q
from rest_framework_simplejwt.tokens import RefreshToken
from .utils import *
from .models import SuperAdmin, Admin, Trainer, Trainee
from .serializers import SuperAdminSerializer, AdminSerializer, TrainerSerializer, TraineeSerializer


# Utility: Check if email exists in any role table
def email_exists(email):
    return (
        SuperAdmin.objects.filter(email=email).exists() or
        Admin.objects.filter(email=email).exists() or
        Trainer.objects.filter(email=email).exists() or
        Trainee.objects.filter(email=email).exists()
    )


# Registration Views for each role

class SuperAdminRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = SuperAdminSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'SuperAdmin registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = AdminSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Admin registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TrainerRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = TrainerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Trainer registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TraineeRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = TraineeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Trainee registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Login API that checks all role tables and returns JWT token

from rest_framework_simplejwt.tokens import RefreshToken, AccessToken
class LoginAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        if not email or not password:
            return Response({'error': 'Email and password are required'}, status=status.HTTP_400_BAD_REQUEST)

        user = None
        role = None

        # Check each role table
        try:
            user = SuperAdmin.objects.get(email=email)
            if not user.is_active:
                return Response({'error': 'Account not activated'}, status=status.HTTP_403_FORBIDDEN)
            if user.check_password(password):
                role = 'super_admin'
        except SuperAdmin.DoesNotExist:
            pass

        if not user:
            try:
                user = Admin.objects.get(email=email)
                if not user.is_active:
                    return Response({'error': 'Account not activated'}, status=status.HTTP_403_FORBIDDEN)
                if user.check_password(password):
                    role = 'admin'
                else:
                    user = None
            except Admin.DoesNotExist:
                pass

        if not user:
            try:
                user = Trainer.objects.get(email=email)
                if not user.is_active:
                    return Response({'error': 'Account not activated'}, status=status.HTTP_403_FORBIDDEN)
                if user.check_password(password):
                    role = 'trainer'
                else:
                    user = None
            except Trainer.DoesNotExist:
                pass

        if not user:
            try:
                user = Trainee.objects.get(email=email)
                if not user.is_active:
                    return Response({'error': 'Account not activated'}, status=status.HTTP_403_FORBIDDEN)
                if user.check_password(password):
                    role = 'trainee'
                else:
                    user = None
            except Trainee.DoesNotExist:
                pass

        if not user:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        # Update last_login
        user.last_login = timezone.now()
        user.save(update_fields=['last_login'])

        # Generate tokens
        refresh = RefreshToken.for_user(user)
        access = refresh.access_token

        # Add custom claims
        access['user_id'] = str(user.id)
        access['role'] = role
        access['user_code'] = user.user_code

        return Response({
            'refresh': str(refresh),
            'access': str(access),
            'role': role,
            'user_id': str(user.id),
            'user_code': user.user_code,
        }, status=status.HTTP_200_OK)




class OTPVerifyAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')

        for model in [SuperAdmin, Admin, Trainer, Trainee]:
            try:
                user = model.objects.get(email=email)
                if user.otp == otp:
                    user.is_active = True
                    user.otp = ''
                    user.save()
                    return Response({'message': 'Account activated'}, status=200)
                else:
                    return Response({'error': 'Invalid OTP'}, status=400)
            except model.DoesNotExist:
                continue
        return Response({'error': 'User not found'}, status=404)
from django.utils import timezone
from datetime import timedelta

class ResendOTPAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        for model in [SuperAdmin, Admin, Trainer, Trainee]:
            try:
                user = model.objects.get(email=email)
                if user.otp_sent_at and timezone.now() - user.otp_sent_at < timedelta(seconds=10):
                    return Response({'error': 'Please wait 10 seconds before resending OTP'}, status=429)

                otp = generate_otp()
                user.otp = otp
                user.otp_sent_at = timezone.now()
                user.save()
                send_otp_email(user.email, otp, model.__name__.lower())
                return Response({'message': 'OTP resent successfully'}, status=200)
            except model.DoesNotExist:
                continue
        return Response({'error': 'User not found'}, status=404)
"""

"""from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from datetime import timedelta
from rest_framework_simplejwt.tokens import RefreshToken
from .utils import generate_unique_user_code, generate_otp, send_otp_email
from .models import SuperAdmin, Admin, Trainer, Trainee
from .serializers import SuperAdminSerializer, AdminSerializer, TrainerSerializer, TraineeSerializer


def email_exists(email):
    '''Check if email exists in any user table.'''
    return (
        SuperAdmin.objects.filter(email=email).exists() or
        Admin.objects.filter(email=email).exists() or
        Trainer.objects.filter(email=email).exists() or
        Trainee.objects.filter(email=email).exists()
    )


# Role to model & role name mapping for convenience
ROLE_MODELS = {
    'super_admin': SuperAdmin,
    'admin': Admin,
    'trainer': Trainer,
    'trainee': Trainee,
}

# Registration Views

class SuperAdminRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = SuperAdminSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'SuperAdmin registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = AdminSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Admin registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TrainerRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = TrainerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Trainer registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TraineeRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = TraineeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Trainee registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Login View

class LoginAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        if not email or not password:
            return Response({'error': 'Email and password are required'}, status=status.HTTP_400_BAD_REQUEST)

        user = None
        role = None

        # Try each role model
        for role_name, model in ROLE_MODELS.items():
            try:
                candidate = model.objects.get(email=email)
                if not candidate.is_active:
                    return Response({'error': 'Account not activated'}, status=status.HTTP_403_FORBIDDEN)
                if candidate.check_password(password):
                    user = candidate
                    role = role_name
                    break
            except model.DoesNotExist:
                continue

        if not user:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        # Update last_login
        user.last_login = timezone.now()
        user.save(update_fields=['last_login'])

        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)
        access = refresh.access_token

        # Add custom claims
        access['user_id'] = str(user.id)
        access['role'] = role
        access['user_code'] = user.user_code

        return Response({
            'refresh': str(refresh),
            'access': str(access),
            'role': role,
            'user_id': str(user.id),
            'user_code': user.user_code,
        }, status=status.HTTP_200_OK)


# OTP Verification

class OTPVerifyAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')

        if not email or not otp:
            return Response({'error': 'Email and OTP are required'}, status=status.HTTP_400_BAD_REQUEST)

        for role_name, model in ROLE_MODELS.items():
            try:
                user = model.objects.get(email=email)
                if user.otp == otp:
                    user.is_active = True
                    user.otp = ''
                    user.save()
                    return Response({'message': 'Account activated'}, status=status.HTTP_200_OK)
                else:
                    return Response({'error': 'Invalid OTP'}, status=status.HTTP_400_BAD_REQUEST)
            except model.DoesNotExist:
                continue
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)


# Resend OTP

class ResendOTPAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        if not email:
            return Response({'error': 'Email is required'}, status=status.HTTP_400_BAD_REQUEST)

        for role_name, model in ROLE_MODELS.items():
            try:
                user = model.objects.get(email=email)
                if user.otp_sent_at and timezone.now() - user.otp_sent_at < timedelta(seconds=10):
                    return Response({'error': 'Please wait 10 seconds before resending OTP'}, status=status.HTTP_429_TOO_MANY_REQUESTS)

                otp = generate_otp()
                user.otp = otp
                user.otp_sent_at = timezone.now()
                user.save()
                send_otp_email(user.email, otp, role_name)
                return Response({'message': 'OTP resent successfully'}, status=status.HTTP_200_OK)
            except model.DoesNotExist:
                continue

        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from rest_framework_simplejwt.tokens import RefreshToken
from .utils import generate_unique_user_code, generate_otp, send_otp_email
from .models import SuperAdmin, Admin, Trainer, Trainee
from .serializers import SuperAdminSerializer, AdminSerializer, TrainerSerializer, TraineeSerializer
from rest_framework.throttling import ScopedRateThrottle
from .throttling import OTPResendThrottle
import logging
from django.shortcuts import get_object_or_404


logger = logging.getLogger(__name__)

def email_exists(email):
    """Check if email exists in any user table."""
    return (
        SuperAdmin.objects.filter(email=email).exists() or
        Admin.objects.filter(email=email).exists() or
        Trainer.objects.filter(email=email).exists() or
        Trainee.objects.filter(email=email).exists()
    )

ROLE_MODELS = {
    'super_admin': SuperAdmin,
    'admin': Admin,
    'trainer': Trainer,
    'trainee': Trainee,
}

# Registration Views

class SuperAdminRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = SuperAdminSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'SuperAdmin registered successfully. OTP has been sent to the registered email. '}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdminRegisterAPIView(APIView):
    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = AdminSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Admin  registered successfully. OTP has been sent to the registered email.'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class TrainerRegisterAPIView(APIView):
#     def post(self, request):
#         if email_exists(request.data.get('email')):
#             return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
#         serializer = TrainerSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'message': 'Trainer  registered successfully. OTP has been sent to the registered email.'}, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.parsers import MultiPartParser, FormParser

class TrainerRegisterAPIView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = TrainerSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Trainer registered. Please verify OTP."},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class TraineeRegisterAPIView(APIView):
#     def post(self, request):
#         if email_exists(request.data.get('email')):
#             return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
#         serializer = TraineeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'message': 'Trainee   registered successfully. OTP has been sent to the registered email.'}, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser

from .serializers import TraineeSerializer
# from .utils import email_exists   # (wherever your email_exists function is)

class TraineeRegisterAPIView(APIView):
    # ✅ This allows FormData (image + fields) from React
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request):
        if email_exists(request.data.get('email')):
            return Response(
                {'error': 'Email already exists'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = TraineeSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {'message': 'Trainee registered successfully. OTP has been sent to the registered email.'},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Login View

class LoginAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        if not email or not password:
            return Response({'error': 'Email and password are required'}, status=status.HTTP_400_BAD_REQUEST)

        user = None
        role = None

        for role_name, model in ROLE_MODELS.items():
            try:
                candidate = model.objects.get(email=email)
                if not candidate.is_active:
                    return Response({'error': 'Account not activated'}, status=status.HTTP_403_FORBIDDEN)
                if candidate.check_password(password):
                    user = candidate
                    role = role_name
                    break
            except model.DoesNotExist:
                continue

        if not user:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        user.last_login = timezone.now()
        user.save(update_fields=['last_login'])

        refresh = RefreshToken.for_user(user)
        access = refresh.access_token

        access['user_id'] = str(user.id)
        access['role'] = role
        access['user_code'] = user.user_code
        # Prepare file URLs based on role
        file_urls = {}
        if role == 'admin':
            # Adjust these field names to your actual model fields
            file_urls['logo_path'] = getattr(user, 'logo_path', None)
            file_urls['cover_image_path'] = getattr(user, 'cover_image_path', None)
        elif role == 'trainer':
            file_urls['profile_image'] = getattr(user, 'profile_image', None)
        elif role == 'trainee':
            file_urls['profile_image'] = getattr(user, 'profile_image', None)
        elif role == 'super_admin':
            # Add if any file fields exist
            pass

        return Response({
            'refresh': str(refresh),
            'access': str(access),
            'role': role,
            'user_id': str(user.id),
            'file_urls': file_urls,
            'user_code': user.user_code,
        }, status=status.HTTP_200_OK)

# OTP Verification View

class OTPVerifyAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')

        if not email or not otp:
            return Response({'error': 'Email and OTP are required'}, status=status.HTTP_400_BAD_REQUEST)

        for role_name, model in ROLE_MODELS.items():
            try:
                user = model.objects.get(email=email)
                # Check OTP expiration (10 minutes)
                if not user.otp_sent_at or (timezone.now() - user.otp_sent_at).total_seconds() > 600:
                    logger.warning(f"OTP expired for {email} (role: {role_name})")
                    return Response({'error': 'OTP expired. Please request a new one.'}, status=status.HTTP_400_BAD_REQUEST)

                if user.otp == otp:
                    user.is_active = True
                    user.otp = ''
                    user.otp_sent_at = None
                    user.save()

                    logger.info(f"Account activated for {email} (role: {role_name})")

                    return Response({'message': 'Account activated'}, status=status.HTTP_200_OK)
                else:
                    logger.warning(f"Invalid OTP attempt for {email} (role: {role_name})")
                    return Response({'error': 'Invalid OTP'}, status=status.HTTP_400_BAD_REQUEST)
            except model.DoesNotExist:
                continue

        logger.warning(f"OTP verify attempted for non-existent email: {email}")
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)

# Resend OTP View

class ResendOTPAPIView(APIView):
    throttle_classes = [OTPResendThrottle]

    def post(self, request):
        email = request.data.get('email')
        if not email:
            return Response({'error': 'Email is required'}, status=status.HTTP_400_BAD_REQUEST)

        for role_name, model in ROLE_MODELS.items():
            try:
                user = model.objects.get(email=email)
                otp = generate_otp()
                user.otp = otp
                user.otp_sent_at = timezone.now()
                user.save()
                send_otp_email(user.email, otp, role_name)

                logger.info(f"OTP resent to {email} for role {role_name} at {user.otp_sent_at}")

                return Response({'message': 'OTP resent successfully'}, status=status.HTTP_200_OK)
            except model.DoesNotExist:
                continue

        logger.warning(f"Resend OTP requested for non-existent email: {email}")
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import SuperAdmin, Admin, Trainer, Trainee
from .utils import generate_otp, send_otp_email, generate_temp_token, save_token_to_cache, get_email_from_token
from django.utils import timezone

class ForgotPasswordAPIView(APIView):
    def post(self, request):
        email = request.data.get('email')
        if not email:
            return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)

        user = None
        role = None
        for model, r in [(SuperAdmin, 'super_admin'), (Admin, 'admin'), (Trainer, 'trainer'), (Trainee, 'trainee')]:
            try:
                user = model.objects.get(email=email)
                role = r
                break
            except model.DoesNotExist:
                continue

        if not user:
            return Response({"error": "No user found with this email"}, status=status.HTTP_404_NOT_FOUND)

        otp = generate_otp()
        user.otp = otp
        user.otp_sent_at = timezone.now()
        user.save()

        # Pass email_type='forgot_password' here to send the correct template
        send_otp_email(user.email, otp, role, email_type='forgot_password')

        token = generate_temp_token()
        save_token_to_cache(token, email)

        return Response({
            "message": "OTP sent to your email",
            "token": token  # This is used in reset step
        }, status=status.HTTP_200_OK)


class ResetPasswordAPIView(APIView):
    def post(self, request):
        token = request.data.get('token')
        otp = request.data.get('otp')
        new_password = request.data.get('new_password')
        confirm_password = request.data.get('confirm_password')

        if not all([token, otp, new_password, confirm_password]):
            return Response({"error": "All fields are required"}, status=status.HTTP_400_BAD_REQUEST)

        if new_password != confirm_password:
            return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)

        email = get_email_from_token(token)
        if not email:
            return Response({"error": "Invalid or expired token"}, status=status.HTTP_400_BAD_REQUEST)

        user = None
        for model in [SuperAdmin, Admin, Trainer, Trainee]:
            try:
                user = model.objects.get(email=email)
                break
            except model.DoesNotExist:
                continue

        if not user or user.otp != otp:
            return Response({"error": "Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(new_password)
        user.otp = ''
        user.save()

        return Response({"message": "Password has been reset successfully"}, status=status.HTTP_200_OK)




from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Admin, Trainer, Trainee
from .serializers import AdminSerializer, TrainerSerializer, TraineeSerializer

# ------------------- ADMIN -------------------
@api_view(['GET'])
def get_all_admins(request):
    admins = Admin.objects.all()
    serializer = AdminSerializer(admins, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_admin_by_id(request, pk):
    try:
        admin = Admin.objects.get(pk=pk)
    except Admin.DoesNotExist:
        return Response({"message": "Admin not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = AdminSerializer(admin)
    return Response(serializer.data, status=status.HTTP_200_OK)


# ------------------- TRAINER -------------------
@api_view(['GET'])
def get_all_trainers(request):
    trainers = Trainer.objects.all()
    serializer = TrainerSerializer(trainers, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_trainer_by_id(request, pk):
    try:
        trainer = Trainer.objects.get(pk=pk)
    except Trainer.DoesNotExist:
        return Response({"message": "Trainer not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = TrainerSerializer(trainer)
    return Response(serializer.data, status=status.HTTP_200_OK)


# ------------------- TRAINEE -------------------
@api_view(['GET'])
def get_all_trainees(request):
    trainees = Trainee.objects.all()
    serializer = TraineeSerializer(trainees, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_trainee_by_id(request, pk):
    try:
        trainee = Trainee.objects.get(pk=pk)
    except Trainee.DoesNotExist:
        return Response({"message": "Trainee not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = TraineeSerializer(trainee)
    return Response(serializer.data, status=status.HTTP_200_OK)


from rest_framework.decorators import api_view
from .models import Trainee
from rest_framework.response import Response
from rest_framework import status


@api_view(['DELETE'])
def delete_trainee(request, pk):
    try:
        trainee = Trainee.objects.get(pk=pk)
        trainee.delete()
        return Response(
            {"message": "Trainee deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
    except Trainee.DoesNotExist:
        return Response(
            {"message": "Trainee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Trainee
from .serializers import TraineeSerializer


@api_view(['PUT'])
def update_trainee(request, pk):
    try:
        trainee = Trainee.objects.get(pk=pk)
    except Trainee.DoesNotExist:
        return Response({"message": "Trainee not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = TraineeSerializer(trainee, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



from rest_framework import viewsets
from .models import Course
from .serializers import CourseSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer



from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import SuperAdmin, Admin, Trainer, Trainee, Course
from .serializers import (
    SuperAdminSerializer,
    AdminSerializer,
    TrainerSerializer,
    TraineeSerializer,
    CourseSerializer,
)


# ================= SUPER ADMIN =================
class SuperAdminViewSet(viewsets.ModelViewSet):
    queryset = SuperAdmin.objects.all()
    serializer_class = SuperAdminSerializer


# ================= ADMIN =================
class AdminViewSet(viewsets.ModelViewSet):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer


# ================= TRAINER =================
class TrainerViewSet(viewsets.ModelViewSet):
    queryset = Trainer.objects.all()
    serializer_class = TrainerSerializer

    # @action(detail=True, methods=['patch'])
    # def update_status(self, request, pk=None):
    #     trainer = self.get_object()
    #     is_active = request.data.get("is_active")

    #     if is_active is None:
    #         return Response({"error": "is_active field required"}, status=400)

    #     trainer.is_active = is_active
    #     trainer.save()

    #     return Response({"message": "Trainer status updated"})

    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        obj = self.get_object()
        is_active = request.data.get("is_active")

        if is_active is None:
            return Response({"error": "is_active field required"}, status=400)

        # Convert string to boolean
        if isinstance(is_active, str):
            is_active = is_active.lower() == "true"

        obj.is_active = is_active
        obj.save()

        return Response({"message": "Status updated"})



# ================= TRAINEE =================
class TraineeViewSet(viewsets.ModelViewSet):
    queryset = Trainee.objects.all()
    serializer_class = TraineeSerializer

    # @action(detail=True, methods=['patch'])
    # def update_status(self, request, pk=None):
    #     trainee = self.get_object()
    #     is_active = request.data.get("is_active")

    #     if is_active is None:
    #         return Response({"error": "is_active field required"}, status=400)

    #     trainee.is_active = is_active
    #     trainee.save()

    #     return Response({"message": "Trainee status updated"})


    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        obj = self.get_object()
        is_active = request.data.get("is_active")

        if is_active is None:
            return Response({"error": "is_active field required"}, status=400)

        # Convert string to boolean
        if isinstance(is_active, str):
            is_active = is_active.lower() == "true"

        obj.is_active = is_active
        obj.save()

        return Response({"message": "Status updated"})


# ================= COURSE =================
# class CourseViewSet(viewsets.ModelViewSet):
#     queryset = Course.objects.all()
#     serializer_class = CourseSerializer



from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Batch
from .serializers import BatchSerializer


# GET all batches & POST new batch
@api_view(['GET', 'POST'])
def batch_list_create(request):

    # GET
    if request.method == 'GET':
        batches = Batch.objects.all()
        serializer = BatchSerializer(batches, many=True)
        return Response(serializer.data)

    # POST
    if request.method == 'POST':
        serializer = BatchSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("SERIALIZER ERRORS:", serializer.errors) 
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# GET single, PATCH update, DELETE
@api_view(['GET', 'PATCH', 'DELETE'])
def batch_detail(request, pk):

    try:
        batch = get_object_or_404(Batch, batch_id=pk)
    except Batch.DoesNotExist:
        return Response({"error": "Batch not found"}, status=status.HTTP_404_NOT_FOUND)

    # GET single batch
    if request.method == 'GET':
        serializer = BatchSerializer(batch)
        return Response(serializer.data)

    # PATCH update
    if request.method == 'PATCH':
        serializer = BatchSerializer(batch, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE batch
    if request.method == 'DELETE':
        batch.delete()
        return Response({"message": "Batch deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
