from rest_framework import viewsets, permissions
from .models import Company, Metal, Lot, Transaction
from .serializers import CompanySerializer, MetalSerializer, LotSerializer, TransactionSerializer

class MetalViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Metal.objects.all()
    serializer_class = MetalSerializer
    permission_classes = [permissions.AllowAny]

class LotViewSet(viewsets.ModelViewSet):
    queryset = Lot.objects.all().select_related('metal','seller')
    serializer_class = LotSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]
