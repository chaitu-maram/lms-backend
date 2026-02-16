

# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import CourseViewSet
# from .views import batch_list_create, batch_detail


# from .views import (
#     SuperAdminRegisterAPIView, AdminRegisterAPIView, TrainerRegisterAPIView, TraineeRegisterAPIView,
#     LoginAPIView, ForgotPasswordAPIView, ResetPasswordAPIView, OTPVerifyAPIView, ResendOTPAPIView,
#     get_all_admins, get_admin_by_id,
#     get_all_trainers, get_trainer_by_id,
#     get_all_trainees, get_trainee_by_id,
# )

# router = DefaultRouter()
# router.register(r'courses', CourseViewSet, basename='course')

# from rest_framework.routers import DefaultRouter
# from .views import (
#     SuperAdminViewSet,
#     AdminViewSet,
#     TrainerViewSet,
#     TraineeViewSet,
#     CourseViewSet,
# )

# router = DefaultRouter()
# router.register(r'superadmins', SuperAdminViewSet)
# router.register(r'admins', AdminViewSet)
# router.register(r'trainers', TrainerViewSet)
# router.register(r'trainees', TraineeViewSet)
# router.register(r'courses', CourseViewSet)

# urlpatterns = router.urls



# urlpatterns = [
#     # ---------------- AUTH & REGISTRATION ----------------
#     path('register/superadmin/', SuperAdminRegisterAPIView.as_view(), name='register-superadmin'),
#     path('register/admin/', AdminRegisterAPIView.as_view(), name='register-admin'),
#     path('register/trainer/', TrainerRegisterAPIView.as_view(), name='register-trainer'),
#     path('register/trainee/', TraineeRegisterAPIView.as_view(), name='register-trainee'),

#     path('user-login/', LoginAPIView.as_view(), name='login'),
#     path('forgot-password/', ForgotPasswordAPIView.as_view(), name='forgot-password'),
#     path('reset-password/', ResetPasswordAPIView.as_view(), name='reset-password'),
#     path('otp-verify/', OTPVerifyAPIView.as_view(), name='otp-verify'),
#     path('otp-resend/', ResendOTPAPIView.as_view(), name='otp-resend'),

#     # ---------------- ADMIN ----------------
#     path('list_of_admins/', get_all_admins, name='get-all-admins'),
#     path('admins/<uuid:pk>/', get_admin_by_id, name='get-admin-by-id'),

#     # ---------------- TRAINER ----------------
#     path('list_of_trainers/', get_all_trainers, name='get-all-trainers'),
#     path('trainers/<uuid:pk>/', get_trainer_by_id, name='get-trainer-by-id'),

#     # ---------------- TRAINEE ----------------
#     path('list_of_trainees/', get_all_trainees, name='get-all-trainees'),
#     path('trainees/<uuid:pk>/', get_trainee_by_id, name='get-trainee-by-id'),



#     path('', include(router.urls)),

#     path('batches/', batch_list_create, name='batch-list-create'),
#     path('batches/<str:pk>/', batch_detail, name='batch-detail'),


# ]


from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SuperAdminRegisterAPIView, AdminRegisterAPIView, TrainerRegisterAPIView, TraineeRegisterAPIView,delete_trainee,update_trainee,
    LoginAPIView, ForgotPasswordAPIView, ResetPasswordAPIView, OTPVerifyAPIView, ResendOTPAPIView,
    get_all_admins, get_admin_by_id,
    get_all_trainers, get_trainer_by_id,
    get_all_trainees, get_trainee_by_id,
    SuperAdminViewSet, AdminViewSet, TrainerViewSet, TraineeViewSet, CourseViewSet,
    batch_list_create, batch_detail
)

router = DefaultRouter()
router.register(r'superadmins', SuperAdminViewSet)
router.register(r'admins', AdminViewSet)
router.register(r'trainers', TrainerViewSet)
router.register(r'trainees', TraineeViewSet)
router.register(r'courses', CourseViewSet)

urlpatterns = [

    # -------- AUTH & REGISTRATION --------
    path('register/superadmin/', SuperAdminRegisterAPIView.as_view()),
    path('register/admin/', AdminRegisterAPIView.as_view()),
    path('register/trainer/', TrainerRegisterAPIView.as_view()),
    path('register/trainee/', TraineeRegisterAPIView.as_view()),

    path('user-login/', LoginAPIView.as_view()),
    path('forgot-password/', ForgotPasswordAPIView.as_view()),
    path('reset-password/', ResetPasswordAPIView.as_view()),
    path('otp-verify/', OTPVerifyAPIView.as_view()),
    path('otp-resend/', ResendOTPAPIView.as_view()),

    # -------- ADMIN --------
    path('list_of_admins/', get_all_admins),
    path('admins/<uuid:pk>/', get_admin_by_id),

    # -------- TRAINER --------
    path('list_of_trainers/', get_all_trainers),
    path('trainers/<uuid:pk>/', get_trainer_by_id),

    # -------- TRAINEE --------
    # path('list_of_trainees/', get_all_trainees),
    # path('trainees/<uuid:pk>/', get_trainee_by_id),

    path('list_of_trainees/', get_all_trainees),
path('register/trainee/', get_trainee_by_id),
path('trainees/<uuid:pk>/update/', update_trainee),
path('trainees/<uuid:pk>/delete/', delete_trainee),


    # -------- BATCH --------
    path('batches/', batch_list_create),
    path('batches/<str:pk>/', batch_detail),

    # -------- ROUTER --------
    path('', include(router.urls)),
]
