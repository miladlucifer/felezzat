from rest_framework import serializers
from .models import Company, Metal, Lot, Transaction

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = '__all__'

class MetalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Metal
        fields = '__all__'

class LotSerializer(serializers.ModelSerializer):
    metal = MetalSerializer(read_only=True)
    seller = CompanySerializer(read_only=True)
    class Meta:
        model = Lot
        fields = '__all__'

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'
