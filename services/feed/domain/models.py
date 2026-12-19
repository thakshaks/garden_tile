from django.db import models


class Entry(models.Model):
    post_id = models.BigIntegerField(primary_key=True)
    version = models.BigIntegerField()
    published = models.DateTimeField(null=True, db_index=True)
    likes = models.PositiveIntegerField()

    @classmethod
    def apply(cls, event):
        row, created = cls.objects.select_for_update().get_or_create(
            post_id=int(event["id"]), defaults={
                "version": int(event["version"]), "published": event["published"] or None,
                "likes": int(event["likes"])})
        if not created and row.version < int(event["version"]):
            row.version = int(event["version"])
            row.published = event["published"] or None
            row.likes = int(event["likes"])
            row.save()
