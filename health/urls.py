from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import ClinicViewSet, DoctorViewSet, HealthRecordViewSet

router = DefaultRouter()
router.register(r'clinics', ClinicViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'records', HealthRecordViewSet, basename='records')

urlpatterns = [
    path('', include(router.urls)),
]
