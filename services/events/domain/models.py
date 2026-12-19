from django.db import models


class Event(models.Model):
    host = models.BigIntegerField(db_index=True)
    organiser = models.CharField(max_length=80)
    public = models.BooleanField()
    groups = models.JSONField(default=list)
    forwarded = models.JSONField(default=list)
    title = models.CharField(max_length=90)
    category = models.CharField(max_length=20)
    theme = models.CharField(max_length=20)
    venue = models.CharField(max_length=140)
    details = models.CharField(max_length=1500, blank=True)
    start = models.DateTimeField()
    end = models.DateTimeField(db_index=True)
    lat = models.FloatField(null=True, blank=True)
    lon = models.FloatField(null=True, blank=True)


class Registration(models.Model):
    event = models.ForeignKey(Event, related_name="guests", on_delete=models.CASCADE)
    person = models.BigIntegerField()
    name = models.CharField(max_length=80)

    class Meta:
        unique_together = ("event", "person")
