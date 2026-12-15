from django.contrib.auth.models import User
from rest_framework import serializers


class CitySerializer(serializers.Serializer):
    name = serializers.CharField()
    state = serializers.CharField()
    venue_count = serializers.IntegerField(min_value=0)


# Learning step (Question 3): the first version can be written as a plain
# Serializer. We then replace it with the ModelSerializer below.
#
# class OrganiserSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     username = serializers.CharField()
#
# Final version: only id and username are included. Password is never exposed.
class OrganiserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]
