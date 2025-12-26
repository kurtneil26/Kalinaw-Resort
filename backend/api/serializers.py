from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Users, ResortRooms, Amenities, Reservations, Payments, Reviews
from django.utils import timezone


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = '__all__'

    def create(self, validated_data):
        validated_data['Password'] = make_password(validated_data['Password'])
        return super().create(validated_data)
    
class ResortRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResortRooms
        fields = '__all__'

class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenities
        fields = '__all__'


class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservations
        fields = '__all__'

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payments
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reviews
        fields = '__all__'