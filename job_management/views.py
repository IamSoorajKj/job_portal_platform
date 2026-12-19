from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

from accounts.permissions import IsEmployer

from job_management.serializers import JobSerializer
from job_management.models import Job
from rest_framework import authentication,permissions
# Create your views here.

class JobListCreateView(ListCreateAPIView):

  authentication_classes=[authentication.TokenAuthentication]
  permission_classes = [IsEmployer]
  serializer_class=JobSerializer
  queryset=Job.objects.all()

  def perform_create(self,serializer):
    serializer.save(employer=self.request.user)

class JobRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):
  authentication_classes=[authentication.TokenAuthentication]
  permission_classes = [IsEmployer]
  serializer_class=JobSerializer
  queryset=Job.objects.all()
