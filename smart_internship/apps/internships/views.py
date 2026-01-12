from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Internship
from .serializers import InternshipSerializer


class InternshipViewSet(viewsets.ModelViewSet):
    queryset = Internship.objects.all()
    serializer_class = InternshipSerializer
    permission_classes = [IsAuthenticated]
