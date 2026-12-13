import json
import os
from pathlib import Path
from django.db import migrations


def seed(apps, schema_editor):
    Toy = apps.get_model("toys", "Toy")

    if os.getenv("RENDER") and not Toy.objects.exists():
        fixture = (
            Path(__file__).resolve().parents[1]
            / "fixtures"
            / "sample_toys.json"
        )

        data = json.loads(
            fixture.read_text(encoding="utf-8")
        )

        for record in data:
            Toy.objects.create(**record["fields"])


class Migration(migrations.Migration):

    dependencies = [
        ("toys", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            seed,
            migrations.RunPython.noop
        ),
    ]