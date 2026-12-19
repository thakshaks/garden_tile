from datetime import timedelta
from django.test import TestCase
from django.utils.timezone import now
from .models import Entry
from .ranking import ordered


class Ranking(TestCase):
    def test_versioning_and_tombstones(self):
        event = dict(id=1, version=1, likes=4, published=now().isoformat())
        Entry.apply(event)
        Entry.apply(event)
        Entry.apply(dict(event, version=3, published=""))
        Entry.apply(dict(event, version=2))
        self.assertEqual(Entry.objects.count(), 1)
        self.assertEqual(ordered([1], False), [])

    def test_likes_age_and_eligibility(self):
        for pk, hours, likes in [(1, 0, 0), (2, 1, 5), (3, 120, 6), (4, 0, 40)]:
            Entry.objects.create(post_id=pk, version=1, likes=likes,
                                 published=now()-timedelta(hours=hours))
        self.assertEqual(ordered([1, 2, 3], False), [1, 2, 3])
        self.assertEqual(ordered([1, 2, 3], True), [2, 1, 3])
