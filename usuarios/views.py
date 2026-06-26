from django.contrib.auth.models import User
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import RegistroSerializer, PerfilSerializer


class RegistroView(generics.CreateAPIView):
    """
    POST /api/register/
    Cualquiera puede registrarse, por eso usamos AllowAny.
    """
    queryset = User.objects.all()
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]


class PerfilView(APIView):
    """
    GET /api/profile/
    Solo un usuario autenticado (con su token) puede ver esto.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = PerfilSerializer(request.user)
        return Response(serializer.data)