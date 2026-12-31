"""Executed inside the disposable Core container by demo.py, never at startup."""
from datetime import timedelta
from urllib.request import urlopen

from django.conf import settings
from django.contrib.auth.models import Group, User
from django.core.files.base import ContentFile
from django.test import Client
from django.utils.timezone import now

from domain.models import (Community, FeedEvent, Follow, Journal, Membership,
                           Plant, Post, Profile, Reminder)
from domain.posts import prepare

MARKER = "garden-tile-judge-demo-v1"
EXPANDED = "garden-tile-judge-demo-v2"
PASSWORD = "Balcony!2026"
TODAY = now().date()


def account(alias, name, kind="personal"):
    email = alias + "@example.com"
    user = User.objects.create_user(email, email, PASSWORD)
    return Profile.objects.create(owner=user, name=name, kind=kind)


def session(person):
    client = Client()
    result = client.post("/auth/login/", dict(email=person.owner.email,
                         password=PASSWORD, kind=person.kind))
    if result.status_code != 200 or result.json()["active"] != person.pk:
        raise RuntimeError("Demo login failed for " + person.name)
    return client


def send(client, person, route, action, **fields):
    result = client.post("/" + route + "/", dict(profile=person.pk, action=action, **fields))
    if result.status_code != 200:
        raise RuntimeError(f"{route} {action}: {result.content[:300]!r}")


def photo(index):
    with urlopen(f"http://frontend/garden/{index}.jpg", timeout=15) as source:
        return prepare(ContentFile(source.read(), name="garden.jpg"))


def garden(owner):
    plants = [
        ("Basil", "Kitchen window", 27, "The first leaves unfolded.",
         "Moved it into its own pot.", "Pinched the tips for tonight's pasta.", "Check soil moisture"),
        ("Cherry tomato", "Sunny terrace", 24, "Sowed six seeds in a tray.",
         "Tied the tallest stem to a stake.", "Picked the first three ripe tomatoes.", "Check the tomato ties"),
        ("Aloe vera", "East balcony", 6, "Separated a small pup.",
         "A new leaf appeared in the centre.", "The new pot drains well.", "Inspect the drainage hole"),
    ]
    for i, (name, spot, image, first, middle, last, task) in enumerate(plants):
        plant = Plant.objects.create(owner=owner, name=name, location=spot,
                                     planted=TODAY - timedelta(days=90))
        for age, note, pic in [(90, first, [18, 3, None][i]), (30, middle, None), (1, last, image)]:
            Journal.objects.create(plant=plant, day=TODAY - timedelta(days=age),
                                   note=note, photo=photo(pic) if pic else "")
        Reminder.objects.create(plant=plant, task=task, due=now() + timedelta(days=i+1),
                                interval=7)


def seed():
    me, mira, ravi, neha = people = [
        account("demo", "Asha Rao"), account("mira", "Mira Shah"),
        account("ravi", "Ravi Sen"), account("neha", "Neha Patil")]
    org = account("events", "Pune Garden Collective", "organisation")
    clients = {p: session(p) for p in [*people, org]}
    for i, person in enumerate(people):
        Follow.objects.create(person=person, organisation=org)
        if person != me:
            Plant.objects.create(owner=person, name="Cherry tomato", location="Terrace")
        send(clients[person], person, "location", "save", label="Pune, Maharashtra",
             lat=18.52, lon=73.85 + i * .01, radius=5, share="yes" if i else "no")
    garden(me)
    clubs = []
    for name, members in [("Pune Balcony Gardeners", people),
                          ("Saturday Seed Swap", [mira, me, neha]),
                          ("Terrace Harvest Club", [ravi, me, mira])]:
        club = Community.objects.create(name=name, creator=members[0])
        clubs.append(club)
        for person in members:
            Membership.objects.create(group=club, person=person,
                                      role="admin" if person == members[0] else "contributor")

    for i, (author, title, text, image, club) in enumerate([
        (mira, "First harvest", "Three tomatoes from a single balcony pot. What ripened this week?", 24, 2),
        (org, "A walk through the rose garden", "Bring a notebook to our next garden walk.", 25, None),
        (me, "Basil by the window", "The new leaves are finally big enough for pesto.", 27, 0),
        (ravi, "Seeds to share", "I have extra seedlings for our Saturday swap. Bring a small pot.", 18, 1),
        (neha, "Rooting herbs in water", "I took a cutting below a leaf node and removed the lower leaves. "
         "I kept the leaves above the water and changed it every few days. Roots appeared in week two.", None, 0),
        (mira, "A splash of gold", "The first flowers opened this morning.", 7, None),
        (ravi, "Weekend harvest", "Carrots and greens are ready for the neighbourhood fair.", 5, 2),
        (neha, "Windowsill garden", "A new home for a tiny aloe pup.", 6, 0),
    ]):
        post = Post.objects.create(author=author, title=title, body=text, public=club is None,
                                   kind="photo" if image else "blog", photo=photo(image) if image else "",
                                   published=now() - timedelta(hours=i*4))
        if club is not None:
            post.groups.add(clubs[club])
        post.likes.add(*(p for p in people if p != author and
                         (club is None or p.membership_set.filter(group=clubs[club]).exists())))
        if i in (0, 4):
            post.saves.add(me)
        FeedEvent.record(post)

    shops = [
        ("nursery", "Fern Lane Nursery", "nursery", "Koregaon Park",
         [("Basil starter", 65, 27), ("Aloe vera pup", 95, 6), ("Mint cutting", 45, 28)]),
        ("grove", "Little Grove Nursery", "nursery", "Shivajinagar",
         [("Rose sapling", 180, 15), ("Flower seed mix", 55, 7), ("Tomato seedlings", 75, 3)]),
        ("tools", "Urban Garden Supply", "shop", "Deccan",
         [("Hand trowel", 160, 0), ("Seed starting kit", 240, 20)])]
    for i, (alias, name, kind, area, products) in enumerate(shops):
        seller = account(alias, name, "business")
        client = session(seller)
        send(client, seller, "market", "store", name=name, kind=kind, address=area + ", Pune",
             contact=seller.owner.email, lat=18.53 + .01*i, lon=73.85, active="on")
        for product, price, image in products:
            send(client, seller, "market", "create", name=product, price=price, unit="each",
                 available="on", photo=photo(image), description="Collect from " + area + " this week.")
    for person, product, price, unit, image, club in [
        (mira, "Cherry tomatoes", 40, "250 g", 24, 2),
        (ravi, "Carrot bunch", 35, "bunch", 5, 0),
        (neha, "Mixed vegetables", 90, "basket", 2, 1)]:
        send(clients[person], person, "market", "create", groups=[clubs[club].pk],
             name=product, price=price, unit=unit, available="on", photo=photo(image),
             contact=person.owner.email, description="Homegrown. Pick up at the next club meeting.")

    for host, title, category, days, venue, details, club in [
        (mira, "Saturday seed swap", "Showcase", 3, "Courtyard garden",
         "Label your seeds and bring an envelope for the trip home.", 1),
        (org, "Grow herbs in small spaces", "Workshop", 6, "Pune Community Hall",
         "Bring a recycled container and leave with a planted herb.", None),
        (ravi, "Terrace harvest fair", "Fair", 9, "Rooftop pavilion",
         "Share surplus produce and meet the growers behind the stalls.", 2),
        (org, "Balcony in bloom", "Competition", 14, "Garden Collective Hall",
         "Show one flowering plant and tell us how you grew it.", None)]:
        start = (now() + timedelta(days=days)).replace(hour=5, minute=0, second=0, microsecond=0)
        if category == "Showcase":
            start += timedelta(days=(5-start.weekday()) % 7)
        audience = dict(groups=[clubs[club].pk]) if club is not None else dict(lat=18.53, lon=73.86)
        send(clients[host], host, "events", "create", title=title, category=category,
             start=start.isoformat(), end=(start + timedelta(hours=2)).isoformat(),
             venue=venue, details=details, theme="Harvest" if club is not None else "Leaf", **audience)
    for event in clients[me].get("/events/").json()["events"]:
        if event["category"] == "Workshop":
            for guest in (mira, ravi, neha):
                send(clients[guest], guest, "events", "join", id=event["id"])


def expand():
    me = Profile.objects.get(owner__username="demo@example.com", kind="personal")
    org = Profile.objects.get(owner__username="events@example.com", kind="organisation")
    aliases = [("isha", "Isha Kale"), ("dev", "Dev Joshi"), ("tara", "Tara Roy"),
               ("kabir", "Kabir Das"), ("roots", "Roots & Shoots"), ("petal", "Petal House")]
    if User.objects.filter(username__in=[a + "@example.com" for a, _ in aliases]).exists():
        raise RuntimeError("Sample accounts already exist. Stopping to protect existing data.")
    gardeners = [account(a, n) for a, n in aliases[:4]]
    isha, dev, tara, kabir = gardeners
    clients = {}
    for i, person in enumerate(gardeners):
        clients[person] = session(person)
        Follow.objects.create(person=person, organisation=org)
        send(clients[person], person, "location", "save", label="Pune, Maharashtra",
             lat=18.52, lon=73.84 + i * .01, radius=5, share="yes")
    groups = []
    for name, founder in [("Kitchen Herb Circle", isha), ("Pune Flower Walks", tara),
                          ("Small Space Growers", dev)]:
        group = Community.objects.create(name=name, creator=founder)
        groups.append(group)
        for person in [me, *gardeners]:
            Membership.objects.create(group=group, person=person,
                                      role="admin" if person == founder else "contributor")

    stories = [
        (tara, "Roses after the rain", "The petals held little beads of water until noon.", 15, None),
        (dev, "A shelf full of seedlings", "I numbered each pot this time. No more mystery tomatoes!", 3, 2),
        (isha, "Mint for Sunday chai", "Six fresh sprigs from the kitchen window today.", 28, None),
        (kabir, "A sunny corner", "Has anyone tried a flower box on a west-facing rail?", 7, 1),
        (tara, "Aloe pups to swap", "I have two small plants to trade for herbs.", 6, None),
        (dev, "From seed to salad", "We picked the last tomatoes just before lunch.", 24, None),
        (isha, "Basil exchange", "Bring a labelled cutting to the courtyard on Saturday.", 27, 0),
        (kabir, "What fits in one basket?", "The entire rooftop harvest, just barely.", 2, None),
        (tara, "Our next photo walk", "Meet by the rose beds at eight. Phone cameras welcome.", 25, 1),
        (dev, "My balcony notebook", "I drew the balcony at breakfast, lunch and sunset. The sunniest spot turned out to be beside the door.", None, None),
        (isha, "Growing from kitchen scraps", "Which herbs have rooted on your windowsill?", 18, 0),
        (kabir, "Carrot day", "The smallest carrots disappeared first at our family picnic.", 5, None),
    ]
    for i, (author, title, body, image, group) in enumerate(stories):
        post = Post.objects.create(author=author, title=title, body=body, public=group is None,
                                   kind="photo" if image else "blog", photo=photo(image) if image else "",
                                   published=now() - timedelta(hours=1 + i * 3))
        if group is not None:
            post.groups.add(groups[group])
        post.likes.add(*[p for p in gardeners if p != author][:1 + i % 3])
        FeedEvent.record(post)

    for i, (alias, name) in enumerate(aliases[4:]):
        seller = account(alias, name, "business")
        client = session(seller)
        area = ["Camp", "Erandwane"][i]
        send(client, seller, "market", "store", name=name, kind="nursery", address=area + ", Pune",
             contact=seller.owner.email, lat=18.51, lon=73.84 + i * .02, active="on")
        stock = [
            [("Sweet basil pot", 80, 27), ("Spearmint duo", 90, 28), ("Balcony tomato kit", 140, 3)],
            [("Miniature rose", 220, 15), ("Golden flower mix", 60, 7), ("Aloe starter pot", 110, 6)],
        ]
        for product, price, image in stock[i]:
            send(client, seller, "market", "create", name=product, price=price, unit="each",
                 available="on", photo=photo(image), description="Weekend pickup in " + area + ".")
    for person, product, price, image, group in [
        (isha, "Fresh mint bunch", 20, 28, 0), (dev, "Salad tomatoes", 45, 24, 2),
        (kabir, "Baby carrots", 35, 5, 2)]:
        send(clients[person], person, "market", "create", groups=[groups[group].pk],
             name=product, price=price, unit="pack", available="on", photo=photo(image),
             contact=person.owner.email, description="Collect at the next garden club meetup.")


if settings.PRODUCTION:
    raise RuntimeError("Demo data is disabled in production.")
if Group.objects.filter(name=MARKER).exists():
    print("Demo already installed. Existing changes preserved.")
elif User.objects.exists():
    raise RuntimeError("Refusing to seed a nonempty database. See the demo troubleshooting guide.")
else:
    seed()
    Group.objects.create(name=MARKER)
    print("Garden Tile demo installed.")

if not Group.objects.filter(name=EXPANDED).exists():
    expand()
    Group.objects.create(name=EXPANDED)
    print("Added four gardeners, three groups, twelve posts, two nurseries and nine listings.")
