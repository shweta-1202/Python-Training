from rest_framework import serializers
from .models import StudentEntity

class StudentEntitySerializer(serializers.ModelSerializer):
    model=StudentEntity
    fields = '__all__'#fields that need to serialize