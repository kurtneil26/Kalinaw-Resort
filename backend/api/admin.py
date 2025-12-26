from django.contrib import admin
from .models import Users, ResortRooms, Amenities, Reservations, Payments, Reviews


# Register your models here.
admin.site.register(Users)
admin.site.register(ResortRooms)
admin.site.register(Amenities)
admin.site.register(Reservations)  
admin.site.register(Payments)
admin.site.register(Reviews)