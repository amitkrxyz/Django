from rest_framework import serializers
from .models import Todo
from django.contrib.auth.models import User

class TodoSerialzers(serializers.ModelSerializer):
    class Meta:
         model = Todo
         fields= '__all__'

    def validate_title(self,value:str):
         if not value.strip():
            raise serializers.ValidationError("This field may not be Empty.")
         return value
    
    def validate_description(self,value:str):
         if not value.strip():
            raise serializers.ValidationError("This field may not be Empty.")
         return value
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model= User 
        fields = ['username','email', 'id']