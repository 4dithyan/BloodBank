from django.db import models
from adminapp.models import Tbl_location

# Create your models here.
class Tbl_login(models.Model):
    loginid = models.AutoField(primary_key=True)
    username = models.CharField(max_length=25)
    password = models.CharField(max_length=25)
    role = models.CharField(max_length=25)
    status = models.CharField(max_length=25)

class Tbl_bloodcenter(models.Model):
    bloodbank_id = models.AutoField(primary_key=True)
    bloodbankname = models.CharField(max_length=25)
    location = models.ForeignKey(Tbl_location, on_delete=models.CASCADE)
    phone = models.BigIntegerField()
    email = models.CharField(max_length=25) 
    file = models.ImageField() 
    login = models.ForeignKey(Tbl_login,on_delete=models.CASCADE)

class Tbl_donor(models.Model):
    donor_id = models.AutoField(primary_key=True)
    donorname = models.CharField(max_length=25)
    location = models.ForeignKey(Tbl_location, on_delete=models.CASCADE)
    phone = models.BigIntegerField()
    email = models.CharField(max_length=25)
    gender = models.CharField(max_length=25)
    date_of_birth = models.DateField()
    idproof = models.ImageField()
    lastdonationdate = models.DateField()
    login = models.ForeignKey(Tbl_login,on_delete=models.CASCADE)

