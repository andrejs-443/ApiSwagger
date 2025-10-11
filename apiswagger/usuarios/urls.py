from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import PacienteViewSet, PacienteLoginView

router = DefaultRouter()
router.register(r'usuarios', PacienteViewSet, basename='usuarios')

urlpatterns = [
    path('', include(router.urls)),
    path('login/', PacienteLoginView.as_view(), name='login-paciente'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]