from unittest.mock import patch
from django.test import TestCase
from .models import Membership, FeedEvent
from . import test_posts


class Timeline(TestCase):
    setUp = test_posts.Posts.setUp
    run_action = test_posts.Posts.run_action
    send = test_posts.Posts.send
    read = test_posts.Posts.read

    @patch("domain.timeline.rank")
    def test_scope_checked_even_for_stale_ranking(self, rank):
        group = self.send(audience="groups", groups=[self.group]).json()["id"]
        public = self.send("ngo").json()["id"]
        draft = self.send(action="draft").json()["id"]
        rank.return_value = {"ids": [group, public, draft], "next": None}
        self.assertFalse(self.read(tab="home"))
        self.assertEqual([p["id"] for p in self.read(tab="trending")], [public])
        self.run_action("guest", "follow", target=self.clients["ngo"].session["active"])
        member = Membership.objects.create(group_id=self.group, person_id=self.guest,
                                         role="contributor")
        self.assertEqual([p["id"] for p in self.read(tab="home")], [group, public])
        member.delete()
        self.assertEqual([p["id"] for p in self.read(tab="home", cursor="old")], [public])
        self.run_action("guest", "unfollow", target=self.clients["ngo"].session["active"])
        self.assertFalse(self.read(tab="home"))

    def test_outbox(self):
        pk = self.send(action="draft").json()["id"]
        events = FeedEvent.objects.filter(post_id=pk).order_by("pk")
        self.assertFalse(events.exists())
        self.send(id=pk)
        self.send("guest", "like", id=pk)
        self.send("guest", "unlike", id=pk)
        self.send(action="delete", id=pk)
        self.assertEqual(list(events.values_list("likes", flat=True)), [0, 1, 0, 0])
        self.assertIsNone(events.last().published)

    @patch("domain.timeline.rank", side_effect=TimeoutError)
    def test_failure_is_closed(self, rank):
        self.assertEqual(self.clients["guest"].get("/posts/?tab=home").status_code, 503)
