from django.shortcuts import render
from rest_framework import viewsets
from django.contrib.auth.hashers import check_password
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser


# Create your views here.
from .models import (
    Users, ResortRooms, Amenities, Reservations, Payments, Reviews)


from .serializers import (
    UserSerializer, ResortRoomSerializer, AmenitySerializer,
    ReservationSerializer, PaymentSerializer, ReviewSerializer)


class UserViewSet(viewsets.ModelViewSet):
    queryset = Users.objects.all()
    serializer_class = UserSerializer
    parser_classes = (MultiPartParser, FormParser, JSONParser)

class ResortRoomViewSet(viewsets.ModelViewSet):
    queryset = ResortRooms.objects.all()
    serializer_class = ResortRoomSerializer
    parser_classes = (MultiPartParser, FormParser, JSONParser)


class AmenityViewSet(viewsets.ModelViewSet):
    queryset = Amenities.objects.all()
    serializer_class = AmenitySerializer
    parser_classes = (MultiPartParser, FormParser, JSONParser)



class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservations.objects.all()
    serializer_class = ReservationSerializer
    parser_classes = (MultiPartParser, FormParser, JSONParser)



class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payments.objects.all()
    serializer_class = PaymentSerializer
    parser_classes = (MultiPartParser, FormParser, JSONParser)



class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Reviews.objects.all()
    serializer_class = ReviewSerializer
    parser_classes = (MultiPartParser, FormParser, JSONParser)
