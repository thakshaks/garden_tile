from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Entry", fields=[
            ("post_id", models.BigIntegerField(primary_key=True, serialize=False)),
            ("version", models.BigIntegerField()),
            ("published", models.DateTimeField(null=True, db_index=True)),
            ("likes", models.PositiveIntegerField()),
        ])
    ]
