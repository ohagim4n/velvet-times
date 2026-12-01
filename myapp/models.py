from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Watch (models.Model):
    catogary=models.CharField(max_length=100,null=True,blank=True)
    watch_name=models.CharField(max_length=20,null=True,blank=True)
    watch_price=models.IntegerField(null=True,blank=True)
    watch_img=models.ImageField(upload_to='Watch')


# class Cart_add(models.Model):
#     cart_product = models.ForeignKey(Watch,on_delete=models.CASCADE)
#     quandity = models.IntegerField(null=True)
#     price = models.IntegerField(null=True)


class Cart_add(models.Model):
    cart_product = models.ForeignKey(Watch, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    session_key = models.CharField(max_length=40, null=True, blank=True)
    quantity = models.IntegerField(default=1)
    price = models.IntegerField(null=True)



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    e_mail =models.CharField(max_length=50,null=True)
    location = models.CharField(max_length=30, blank=True)
    birth_date = models.DateField(null=True, blank=True)


    def __str__(self):
        return self.user.username


class Orders(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Watch,on_delete=models.CASCADE)