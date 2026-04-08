from rest_framework import serializers
from .models import Assignment

class AssignmentSerailizer(serializers.ModelSerializer):
    class Meta:
        model=Assignment
        fields='__all__'