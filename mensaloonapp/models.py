from django.db import models
from django.contrib.auth.models import User


class usertype(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    type = models.CharField(max_length=50, null=True)

    def __str__(self):
        return f"{self.user} - {self.type}"


class UserSignup(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    phone = models.CharField(max_length=20, null=True)
    address = models.TextField(null=True)
    image = models.ImageField(upload_to="users/", null=True)

    def __str__(self):
        return self.user.username


class AddStaff(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    phone = models.CharField(max_length=20, null=True)
    address = models.CharField(max_length=50, null=True)

    proof = models.FileField(null=True)
    image = models.FileField(null=True)

    specialization = models.CharField(max_length=50, null=True)

    availability = models.CharField(
        max_length=20,
        choices=[("Available","Available"),("Not Available","Not Available")],
        default="Available"
    )
class AddService(models.Model):

    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True)

    category = models.CharField(max_length=20,null=True)
    service_name = models.CharField(max_length=20,null=True)
    description = models.CharField(max_length=200,null=True)

    price = models.DecimalField(max_digits=10, decimal_places=2,null=True)

    image = models.FileField(null=True)

    duration = models.CharField(max_length=20,null=True)


class Booking(models.Model):

    user = models.ForeignKey(UserSignup,on_delete=models.CASCADE,null=True)
    service = models.ForeignKey(AddService,on_delete=models.CASCADE,null=True)
    staff = models.ForeignKey(AddStaff,on_delete=models.CASCADE,null=True)

    date = models.DateField()
    time = models.TimeField()

    quantity = models.IntegerField(default=1)

    status = models.CharField(max_length=20,default="Pending")

    payment_status = models.CharField(max_length=20,default="Pending")

    total_price = models.DecimalField(max_digits=10,decimal_places=2,null=True)

    rating = models.IntegerField(null=True, blank=True)
    feedback = models.TextField(null=True, blank=True)