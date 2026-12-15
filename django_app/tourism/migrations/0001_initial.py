from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


def seed_catalog(apps, schema_editor):
    Destination = apps.get_model("tourism", "Destination")
    Accommodation = apps.get_model("tourism", "Accommodation")
    Experience = apps.get_model("tourism", "Experience")
    db = schema_editor.connection.alias

    destinations = [
        ("Volcanoes National Park", "volcanoes", "Northern Province", "Mountain gorilla trekking, volcanic scenery, and the foothills of the Virunga range.", "volcanoes.jpg"),
        ("Akagera National Park", "akagera", "Eastern Province", "Big Five wildlife safaris across Rwanda's savannah, lakes, and wetlands.", "akagera.jpg"),
        ("Nyungwe Forest National Park", "nyungwe", "Southern Province", "Ancient rainforest, canopy walks, chimpanzees, and rich biodiversity.", "nyungwe.jpg"),
        ("Lake Kivu", "lake-kivu", "Western Province", "Lakeside beaches, boat cruises, and relaxed stays along Rwanda's beautiful inland sea.", "lakekivu.jpg"),
        ("Kigali City", "kigali", "Kigali", "Rwanda's welcoming capital, with museums, arts, culture, and a lively food scene.", "kigali.jpg"),
        ("King's Palace, Nyanza", "kings-palace", "Southern Province", "Discover Rwanda's royal heritage at the reconstructed traditional palace in Nyanza.", "king_s palace.jpg"),
    ]
    by_slug = {}
    for name, slug, region, summary, image in destinations:
        item, _ = Destination.objects.using(db).get_or_create(
            slug=slug,
            defaults={"name": name, "region": region, "summary": summary, "image": image},
        )
        by_slug[slug] = item

    stays = [
        ("Five Volcanoes Boutique Hotel", "five-volcanoes-boutique-hotel", "Hotel", "FiveVolcanoesBoutiqueHotel.jpg", "volcanoes"),
        ("Mountain Gorilla View Lodge", "mountain-gorilla-view-lodge", "Lodge", "mountaingorillaview.jpg", "volcanoes"),
        ("Sabyinyo Silverback Lodge", "sabyinyo-silverback-lodge", "Lodge", "sabyinyo.jpg", "volcanoes"),
        ("Da Vinci Gorilla Lodge", "da-vinci-gorilla-lodge", "Lodge", "davinci.jpg", "volcanoes"),
        ("Virunga Lodge", "virunga-lodge", "Lodge", "virunga.jpg", "volcanoes"),
        ("Volcana Lodge", "volcana-lodge", "Lodge", "volcana.jpg", "volcanoes"),
        ("Ruzizi Tented Lodge", "ruzizi-tented-lodge", "Lodge", "ruzizi.jpg", "akagera"),
        ("Akagera Game Lodge", "akagera-game-lodge", "Lodge", "akageragamelogde.jpg", "akagera"),
        ("Magashi Safari Camp", "magashi-safari-camp", "Safari camp", "magashicamp.jpg", "akagera"),
        ("Akagera Park Inn", "akagera-park-inn", "Hotel", "akageraparkinn.jpg", "akagera"),
        ("One&Only Nyungwe House", "one-only-nyungwe-house", "Hotel", "oneandonly.jpg", "nyungwe"),
        ("Gisakura Guest House", "gisakura-guest-house", "Guest house", "gisakura.jpg", "nyungwe"),
        ("Migano Hotel", "migano-hotel", "Hotel", "migano.jpg", "nyungwe"),
        ("Lake Kivu Serena Hotel", "lake-kivu-serena-hotel", "Hotel", "serena.jpg", "lake-kivu"),
        ("Cleo Lake Kivu Hotel", "cleo-lake-kivu-hotel", "Hotel", "cleo.jpg", "lake-kivu"),
        ("LUX* Lake Kivu Resort", "lux-lake-kivu-resort", "Resort", "lux.jpg", "lake-kivu"),
        ("Paradise Malahide", "paradise-malahide", "Lodge", "malahide.jpg", "lake-kivu"),
        ("La Paillotte Lodge", "la-paillotte-lodge", "Lodge", "lapaillote.jpg", "lake-kivu"),
        ("Kigali Marriott Hotel", "kigali-marriott-hotel", "Hotel", "marriott.jpg", "kigali"),
        ("Kigali Serena Hotel", "kigali-serena-hotel", "Hotel", "kigaliserena.jpg", "kigali"),
        ("Nyanza Heritage Hotel", "nyanza-heritage-hotel", "Hotel", "heritage.jpg", "kings-palace"),
        ("Dayenu Hotel Nyanza", "dayenu-hotel-nyanza", "Hotel", "dayenu.jpg", "kings-palace"),
    ]
    for name, slug, kind, image, destination_slug in stays:
        Accommodation.objects.using(db).get_or_create(
            slug=slug,
            defaults={"name": name, "kind": kind, "image": image, "destination_id": by_slug[destination_slug].pk},
        )

    experiences = [
        ("Traditional Dance Show", "traditional-dance-show", "See Intore dancers celebrate Rwanda's living cultural heritage.", "dance.jpg"),
        ("Banana Beer Workshop", "banana-beer-workshop", "Learn about a traditional Rwandan brewing craft.", "umutobe.jpg"),
        ("Nyamirambo Neighborhood Tour", "nyamirambo-neighborhood-tour", "Explore Kigali's vibrant Nyamirambo neighborhood with local guides.", "nyamirambo.jpg"),
        ("Kwita Izina Ceremony", "kwita-izina-ceremony", "Learn about Rwanda's annual gorilla naming ceremony and conservation work.", "kwitaIzina.jpg"),
        ("Canopy Walk", "canopy-walk", "Walk above the forest canopy in Nyungwe.", "nyungwe.jpg"),
        ("Lake Kivu Boat Cruise", "lake-kivu-boat-cruise", "Enjoy a boat trip and views across Lake Kivu.", "lakekivu.jpg"),
        ("Akagera Wildlife Safari", "akagera-wildlife-safari", "Look for wildlife across Akagera's savannah and lakes.", "akagera.jpg"),
        ("Kigali City and Memorial Tour", "kigali-city-tour", "Visit Kigali's cultural landmarks with time for local art and history.", "memorial.jpg"),
        ("Heritage Restaurant Visit", "heritage-restaurant-visit", "Enjoy local food near the King's Palace and explore Nyanza's cultural heritage.", "hertagerestaurant.jpg"),
    ]
    for name, slug, description, image in experiences:
        Experience.objects.using(db).get_or_create(
            slug=slug,
            defaults={"name": name, "description": description, "image": image},
        )


class Migration(migrations.Migration):
    initial = True

    dependencies = [("auth", "0012_alter_user_first_name_max_length")]

    operations = [
        migrations.CreateModel(
            name="Destination",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, unique=True)),
                ("slug", models.SlugField(max_length=140, unique=True)),
                ("region", models.CharField(blank=True, max_length=80)),
                ("summary", models.TextField()),
                ("image", models.CharField(blank=True, max_length=120)),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="Experience",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, unique=True)),
                ("slug", models.SlugField(max_length=140, unique=True)),
                ("description", models.TextField(blank=True)),
                ("image", models.CharField(blank=True, max_length=120)),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="Accommodation",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=140, unique=True)),
                ("slug", models.SlugField(max_length=160, unique=True)),
                ("kind", models.CharField(default="Lodge", max_length=40)),
                ("description", models.TextField(blank=True)),
                ("image", models.CharField(blank=True, max_length=120)),
                ("destination", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="accommodations", to="tourism.destination")),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="TravelerProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=120)),
                ("phone", models.CharField(blank=True, max_length=30)),
                ("home_country", models.CharField(blank=True, max_length=80)),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="traveler_profile", to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(max_length=160)),
                ("message", models.TextField()),
                ("created_at", models.DateTimeField(default=django.utils.timezone.now, editable=False)),
                ("submitted_by", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="travel_messages", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Booking",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("phone", models.CharField(blank=True, max_length=30)),
                ("check_in", models.DateField()),
                ("check_out", models.DateField()),
                ("rooms", models.PositiveSmallIntegerField(default=1)),
                ("adults", models.PositiveSmallIntegerField(default=1)),
                ("children", models.PositiveSmallIntegerField(default=0)),
                ("special_requests", models.TextField(blank=True)),
                ("status", models.CharField(choices=[("pending", "Pending"), ("confirmed", "Confirmed"), ("cancelled", "Cancelled")], default="pending", max_length=12)),
                ("created_at", models.DateTimeField(default=django.utils.timezone.now, editable=False)),
                ("accommodation", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="bookings", to="tourism.accommodation")),
                ("destination", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="bookings", to="tourism.destination")),
                ("user", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="travel_bookings", to=settings.AUTH_USER_MODEL)),
                ("experiences", models.ManyToManyField(blank=True, related_name="bookings", to="tourism.experience")),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.RunPython(seed_catalog, migrations.RunPython.noop),
    ]
