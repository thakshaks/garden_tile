from django.contrib.gis.db import models


class Area(models.Model):
    profile = models.BigIntegerField(primary_key=True)
    centre = models.PointField(geography=True)
    label = models.CharField(max_length=240)
    radius = models.PositiveSmallIntegerField(default=10)
    share = models.BooleanField(default=False)


class Place(models.Model):
    """Public discovery records supplied by marketplace and event publishers."""
    source_id = models.CharField(max_length=80)
    kind = models.CharField(max_length=10, choices=[(k, k) for k in ("shop", "nursery", "event")])
    name = models.CharField(max_length=120)
    point = models.PointField(geography=True)
    active = models.BooleanField(default=True)
    ends = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("kind", "source_id")
