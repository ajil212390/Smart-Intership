from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Coordinator
from .serializers import CoordinatorSerializer


class CoordinatorViewSet(viewsets.ModelViewSet):
    queryset = Coordinator.objects.all()
    serializer_class = CoordinatorSerializer
    permission_classes = [IsAuthenticated]
