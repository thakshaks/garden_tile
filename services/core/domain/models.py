from django.conf import settings
from django.db import models


class Profile(models.Model):
    TYPES = ("personal", "business", "organisation")
    kind = models.CharField(max_length=16, choices=[(k, k) for k in TYPES])
    name = models.CharField(max_length=80)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["owner"], condition=models.Q(kind="personal"),
                                    name="single_personal_profile")
        ]


class Staff(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("profile", "user")


class Community(models.Model):
    name = models.CharField(max_length=80)
    creator = models.ForeignKey(Profile, on_delete=models.CASCADE)


class Membership(models.Model):
    group = models.ForeignKey(Community, on_delete=models.CASCADE)
    person = models.ForeignKey(Profile, on_delete=models.CASCADE)
    role = models.CharField(max_length=16, default="invited",
                            choices=[(r, r) for r in ("invited", "admin", "contributor")])

    class Meta:
        unique_together = ("group", "person")


class Follow(models.Model):
    person = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="following")
    organisation = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="followers")

    class Meta:
        unique_together = ("person", "organisation")


class Post(models.Model):
    author = models.ForeignKey(Profile, on_delete=models.CASCADE)
    kind = models.CharField(max_length=8)
    title = models.CharField(max_length=120, blank=True)
    body = models.TextField(blank=True)
    photo = models.FileField(upload_to="posts/", blank=True)
    public = models.BooleanField(default=False)
    groups = models.ManyToManyField(Community, related_name="posts")
    forwarded = models.ManyToManyField(Community, related_name="shares")
    published = models.DateTimeField(null=True, db_index=True)
    likes = models.ManyToManyField(Profile, related_name="liked")
    saves = models.ManyToManyField(Profile, related_name="saved")


class FeedEvent(models.Model):
    post_id = models.BigIntegerField()
    published = models.DateTimeField(null=True)
    likes = models.PositiveIntegerField(default=0)

    @classmethod
    def record(cls, post, deleted=False):
        if post.published:
            cls.objects.create(post_id=post.pk,
                               published=None if deleted else post.published,
                               likes=0 if deleted else post.likes.count())


class Plant(models.Model):
    owner = models.ForeignKey(Profile, on_delete=models.CASCADE)
    name = models.CharField(max_length=80)
    variety = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=100, blank=True)
    planted = models.DateField(null=True, blank=True)


class Journal(models.Model):
    assessment = models.JSONField(null=True, blank=True)
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name="entries")
    day = models.DateField()
    note = models.TextField(blank=True)
    photo = models.FileField(upload_to="garden/", blank=True)

    class Meta:
        ordering = ["-day", "-pk"]


class Reminder(models.Model):
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name="reminders")
    task = models.CharField(max_length=120)
    due = models.DateTimeField(db_index=True)
    interval = models.PositiveIntegerField(default=0)
    notified = models.BooleanField(default=False)

    class Meta:
        ordering = ["due", "pk"]
