from rest_framework import serializers


class DashboardSerializer(serializers.Serializer):

    total_students = serializers.IntegerField()

    total_visitors = serializers.IntegerField()

    currently_inside = serializers.IntegerField()

    today_entries = serializers.IntegerField()

    today_exits = serializers.IntegerField()

    recent_activity = serializers.ListField()
