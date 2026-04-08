from .models import Test
from rest_framework import serializers

class TestSerializer(serializers.ModelSerializer):
    model=Test
    fields='__all__'