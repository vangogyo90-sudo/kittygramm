from rest_framework import viewsets, filters, status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Clinic, Doctor, HealthRecord
from .serializers import ClinicSerializer, DoctorSerializer, HealthRecordSerializer
from django.db.models import Q


class ClinicViewSet(viewsets.ModelViewSet):
    queryset = Clinic.objects.all()
    serializer_class = ClinicSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'address', 'phone']
    ordering = ['name']


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.select_related('clinic').all()
    serializer_class = DoctorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter, DjangoFilterBackend]
    search_fields = ['name', 'clinic__name']
    ordering = ['name']


class HealthRecordViewSet(viewsets.ModelViewSet):
    queryset = HealthRecord.objects.select_related('clinic', 'doctor').all()
    serializer_class = HealthRecordSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter, DjangoFilterBackend]
    ordering = ['-date']
    filterset_fields = ['type', 'date', 'cat_name']
    search_fields = ['cat_name', 'notes', 'doctor__name', 'clinic__name']

    def get_queryset(self):
        qs = super().get_queryset()
        params = self.request.query_params
        start = params.get('start_date')
        end = params.get('end_date')
        typ = params.get('type')
        cat = params.get('cat_name')
        if start:
            qs = qs.filter(date__gte=start)
        if end:
            qs = qs.filter(date__lte=end)
        if typ:
            qs = qs.filter(type=typ)
        if cat:
            qs = qs.filter(cat_name__icontains=cat)
        return qs
