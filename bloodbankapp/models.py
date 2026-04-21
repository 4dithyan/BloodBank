from django.db import models
from adminapp.models import Tbl_bloodgrp
from guestapp.models import Tbl_bloodcenter

# Create your models here.

class Tbl_blood(models.Model):
    blood_id = models.AutoField(primary_key=True)
    bloodgrp_id = models.ForeignKey(Tbl_bloodgrp,on_delete=models.CASCADE)
    stock = models.IntegerField()
    bloodbank_id = models.ForeignKey(Tbl_bloodcenter,on_delete=models.CASCADE)