from django.db import models


class Store(models.Model):
    seller = models.BigIntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    kind = models.CharField(max_length=10, choices=[("shop","Shop"), ("nursery","Nursery")])
    address = models.CharField(max_length=200)
    contact = models.CharField(max_length=120)
    lat = models.FloatField()
    lon = models.FloatField()
    active = models.BooleanField(default=True)


class Listing(models.Model):
    seller = models.BigIntegerField(db_index=True)
    seller_name = models.CharField(max_length=80)
    produce = models.BooleanField()
    groups = models.JSONField(default=list)
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=1000, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=40)
    contact = models.CharField(max_length=120, blank=True)
    available = models.BooleanField(default=True)
    photo = models.BinaryField(blank=True, default=bytes)
    updated = models.DateTimeField(auto_now=True)
