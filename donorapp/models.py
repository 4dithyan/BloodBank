from django.db import models
from datetime import date
from guestapp.models import Tbl_donor,Tbl_bloodcenter
from bloodbankapp.models import Tbl_blood
from adminapp.models import Tbl_bloodgrp,Tbl_location,Tbl_componenet

# Create your models here.

class Tbl_bloodrequest(models.Model):
    request_id = models.AutoField(primary_key=True)
    requestdate = models.DateField(default=date.today)
    requireddate = models.DateField()
    donor = models.ForeignKey(Tbl_donor,on_delete=models.CASCADE)
    bloodgrpid = models.ForeignKey(Tbl_blood,on_delete=models.CASCADE)
    componentid = models.ForeignKey(Tbl_componenet,on_delete=models.CASCADE)
    requiredunit = models.IntegerField()
    purpose = models.CharField(max_length=100)
    status = models.CharField(max_length=25)
    remark = models.CharField(max_length=100)

class Tbl_donorrequest(models.Model):
    drequest_id = models.AutoField(primary_key=True)
    requestdate = models.DateField(default=date.today)
    donor = models.ForeignKey(Tbl_donor,on_delete=models.CASCADE)
    bloodgrp = models.ForeignKey(Tbl_bloodgrp,on_delete=models.CASCADE)
    donatedunit = models.IntegerField()
    donateddate = models.DateField(null=True)
    bloodbank = models.ForeignKey(Tbl_bloodcenter,on_delete=models.CASCADE)
    status = models.CharField(max_length=25)
    remark = models.CharField(max_length=100,null=True)

