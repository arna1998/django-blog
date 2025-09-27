from django.urls import path
from .views import (
    SignUpView, logout_view, custom_password_change,
    CustomPasswordResetView, CustomPasswordResetDoneView,
    CustomPasswordResetConfirmView, CustomPasswordResetCompleteView
)



urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('account/logout/', logout_view, name='logout'),
    path('password/change/', custom_password_change, name='password_change'),
    path('password/reset/', CustomPasswordResetView.as_view(), name='password_reset'),
    path('password/reset/done/', CustomPasswordResetDoneView.as_view(), name='password_reset_done'),
    path('password/reset/<uidb64>/<token>/', CustomPasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password/reset/complete/', CustomPasswordResetCompleteView.as_view(), name='password_reset_complete'),
]