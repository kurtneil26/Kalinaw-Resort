from django.db import models

class Users(models.Model):

    Role_STATUS = [
        ('Admin', 'Admin'),
        ('User', 'User'),
    ]

    Fname = models.CharField(max_length=100)
    Mname = models.CharField(max_length=100, blank=True, null=True)
    Lname = models.CharField(max_length=100)
    Phonenumber = models.CharField(max_length=15)
    Password = models.CharField(max_length=100)
    Role = models.CharField(max_length=50,
                            choices=Role_STATUS,
                            default='User')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.Fname} {self.Lname}"


class ResortRooms (models.Model):
    Room_ID = models.AutoField(primary_key=True)
    Room_Name = models.CharField(max_length=100)
    Room_Type = models.CharField(max_length=100)
    Room_Image = models.ImageField(upload_to='room_images/')
    Capacity = models.IntegerField()
    Price = models.DecimalField(max_digits=10, decimal_places=2)
    Description = models.CharField(max_length=100)
    Status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.Room_Name


class Amenities (models.Model):
    Amenity_ID = models.AutoField(primary_key=True)
    Amenity_Name = models.CharField(max_length=100)
    Description = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Amenity_Name


class Reservations (models.Model):
    Reservation_ID = models.AutoField(primary_key=True)
    Users_ID = models.ForeignKey(Users, on_delete=models.CASCADE)
    Room_ID = models.ForeignKey(ResortRooms, on_delete=models.CASCADE)
    Check_In_Date = models.DateField()
    Check_Out_Date = models.DateField()
    Number_of_Guests = models.IntegerField()
    Total_Price = models.DecimalField(max_digits=10, decimal_places=2)
    Status = models.CharField(max_length=50)
    Created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reservation #{self.Reservation_ID}"


class Payments (models.Model):
    Payment_ID = models.AutoField(primary_key=True)
    Reservation_ID = models.ForeignKey(Reservations, on_delete=models.CASCADE)
    Payment_Method = models.CharField(max_length=50)
    Paid_at = models.DateTimeField(auto_now_add=True)
    Amount = models.DecimalField(max_digits=10, decimal_places=2)
    Status = models.CharField(max_length=50)

    def __str__(self):
        return f"Payment #{self.Payment_ID} for Reservation #{self.Reservation_ID.Reservation_ID}"


class Reviews (models.Model):
    Review_ID = models.AutoField(primary_key=True)
    Users_ID = models.ForeignKey(Users, on_delete=models.CASCADE)
    Room_ID = models.ForeignKey(ResortRooms, on_delete=models.CASCADE)
    Rating = models.IntegerField()
    Comment = models.CharField(max_length=255)
    Created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review #{self.Review_ID} by {self.Users_ID.Fname}"