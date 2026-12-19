from django.contrib.gis.db.models import PointField
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Area", fields=[
            ("profile", models.BigIntegerField(primary_key=True, serialize=False)),
            ("centre", PointField(geography=True, srid=4326)),
            ("label", models.CharField(max_length=240)),
            ("radius", models.PositiveSmallIntegerField(default=10)),
            ("share", models.BooleanField(default=False)),
        ]),
        migrations.CreateModel(name="Place", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("source_id", models.CharField(max_length=80)),
            ("kind", models.CharField(max_length=10, choices=[(k, k) for k in ("shop", "nursery", "event")])),
            ("name", models.CharField(max_length=120)),
            ("point", PointField(geography=True, srid=4326)),
            ("active", models.BooleanField(default=True)),
            ("ends", models.DateTimeField(null=True, blank=True)),
        ], options={"unique_together": {("kind", "source_id")}}),
    ]
