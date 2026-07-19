from rest_framework import serializers
from .models import Gate, AccessLog


class GateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Gate
        fields = "__all__"



class AccessLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessLog
        fields = "__all__"
