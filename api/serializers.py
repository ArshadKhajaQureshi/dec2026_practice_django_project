from rest_framework import serializers

from .models import Student


class StudentSerializer(serializers.Serializer):
    name=serializers.CharField(max_length=100) #accept string inpur, validation happen automatically
    roll=serializers.IntegerField(min_value=1, max_value=100) #accepts integer only
    city=serializers.CharField(max_length=100)    

    def create(self,validated_data):
        return Student.objects.create(**validated_data)
    # Student.objects.create(**name="Arshad", age=25)

    #here **validated_data is a dictionary produced after serializer validation

