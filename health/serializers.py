from rest_framework import serializers
from .models import Clinic, Doctor, HealthRecord


class ClinicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Clinic
        fields = ['id', 'name', 'address', 'phone']


class DoctorSerializer(serializers.ModelSerializer):
    clinic = ClinicSerializer(read_only=True)
    clinic_id = serializers.PrimaryKeyRelatedField(write_only=True, source='clinic', queryset=Clinic.objects.all(), required=False, allow_null=True)

    class Meta:
        model = Doctor
        fields = ['id', 'name', 'clinic', 'clinic_id']


class HealthRecordSerializer(serializers.ModelSerializer):
    clinic = ClinicSerializer(read_only=True)
    clinic_id = serializers.PrimaryKeyRelatedField(write_only=True, source='clinic', queryset=Clinic.objects.all(), required=False, allow_null=True)
    doctor = DoctorSerializer(read_only=True)
    doctor_id = serializers.PrimaryKeyRelatedField(write_only=True, source='doctor', queryset=Doctor.objects.all(), required=False, allow_null=True)

    class Meta:
        model = HealthRecord
        fields = ['id', 'cat_name', 'date', 'type', 'notes', 'clinic', 'clinic_id', 'doctor', 'doctor_id', 'created_at']
