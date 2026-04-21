from django.db import models

# Create your models here.

class Tbl_district(models.Model):
    district_id = models.AutoField(primary_key=True)
    districtname = models.CharField(max_length=25)

class Tbl_bloodgrp(models.Model):
    bloodgrp_id = models.AutoField(primary_key=True)
    bloodgrp = models.CharField(max_length=25)

class Tbl_location(models.Model):
    location_id = models.AutoField(primary_key=True)
    locationname = models.CharField(max_length=25)
    district_id = models.ForeignKey(Tbl_district,on_delete=models.CASCADE)

class Tbl_componenet(models.Model):
    component_id = models.AutoField(primary_key=True)
    component = models.CharField(max_length=25)
