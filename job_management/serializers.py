from rest_framework import serializers

from job_management.models import Job

class JobSerializer(serializers.ModelSerializer):
  class Meta:
    model=Job
    fields="__all__"
    read_only_fields=['employer','created_at']
