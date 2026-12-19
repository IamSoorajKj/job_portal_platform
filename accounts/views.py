from django.shortcuts import render

from rest_framework.generics import CreateAPIView,RetrieveUpdateAPIView

from rest_framework import authentication,permissions

from rest_framework.response import Response

from rest_framework.views import APIView

from accounts.serializers import EmployerSerializer,EmployerProfileSerializer

from accounts.models import EmployerProfile

# Create your views here.

class EmployerCreateView(CreateAPIView):

  serializer_class=EmployerSerializer

class EmployerProfileRetrieveUpdateView(APIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAuthenticated]

  def get(self,request):

    auth_user_profile=EmployerProfile.objects.get(user=request.user)

    serializer_instance=EmployerProfileSerializer(auth_user_profile)

    return Response(serializer_instance.data)
  
  def put(self,request):

    form_data=request.data

    auth_user_profile=EmployerProfile.objects.get(user=request.user)

    serializer_instance=EmployerProfileSerializer(data=form_data,instance=auth_user_profile)

    if serializer_instance.is_valid():

      serializer_instance.save()
      
      return Response(serializer_instance.data)
      
    else:

      return Response(serializer_instance.errors)
