from pathlib import Path

from django.contrib.gis.gdal import DataSource
from django.contrib.gis.utils import LayerMapError, LayerMapping
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from manager.models import AdministrativeBoundary

BOUNDARY_TYPES = [
    choice
    for choice, _ in AdministrativeBoundary._meta.get_field("boundary_type").choices
]


class Command(BaseCommand):
    help = "Load administrative boundaries from a shapefile (.shp) using LayerMapping."

    def add_arguments(self, parser):
        parser.add_argument("shapefile", help="Path to the .shp file.")
        parser.add_argument(
            "--boundary-type",
            choices=BOUNDARY_TYPES,
            default="country",
            help="Boundary type assigned to all loaded features (default: country).",
        )
        parser.add_argument(
            "--name-field", default="NAME", help="Shapefile field for name."
        )
        parser.add_argument(
            "--length-field",
            default="Shape_Leng",
            help="Shapefile field for shape_leng (use '' to skip).",
        )
        parser.add_argument(
            "--area-field",
            default="Shape_Area",
            help="Shapefile field for shape_area (use '' to skip).",
        )
        parser.add_argument(
            "--layer", default=0, help="Layer index or name (default: 0)."
        )
        parser.add_argument(
            "--encoding", default="utf-8", help="Attribute encoding (default: utf-8)."
        )
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Delete existing boundaries of the given --boundary-type first.",
        )
        parser.add_argument(
            "--inspect",
            action="store_true",
            help="Only print the layer's fields, geometry type and SRS, then exit.",
        )

    def handle(self, *args, **options):
        shp_path = Path(options["shapefile"]).resolve()
        if not shp_path.exists() or shp_path.suffix.lower() != ".shp":
            raise CommandError(f"Shapefile not found or not a .shp file: {shp_path}")

        layer_key = options["layer"]
        if isinstance(layer_key, str) and layer_key.isdigit():
            layer_key = int(layer_key)

        ds = DataSource(str(shp_path), encoding=options["encoding"])
        try:
            layer = ds[layer_key]
        except (IndexError, KeyError) as exc:
            raise CommandError(f"Layer '{layer_key}' not found: {exc}")

        if options["inspect"]:
            self.stdout.write(f"Layer: {layer.name}")
            self.stdout.write(f"Features: {len(layer)}")
            self.stdout.write(f"Geometry type: {layer.geom_type}")
            self.stdout.write(f"SRS: {layer.srs.name if layer.srs else 'None'}")
            self.stdout.write("Fields:")
            for name, ftype in zip(layer.fields, layer.field_types):
                self.stdout.write(f"  {name}: {ftype.__name__}")
            return

        mapping = {"name": options["name_field"], "geom": "MULTIPOLYGON"}
        if options["length_field"]:
            mapping["shape_leng"] = options["length_field"]
        if options["area_field"]:
            mapping["shape_area"] = options["area_field"]

        missing = [
            f for k, f in mapping.items() if k != "geom" and f not in layer.fields
        ]
        if missing:
            raise CommandError(
                f"Fields {missing} not in shapefile. Available: {layer.fields}"
            )

        boundary_type = options["boundary_type"]
        try:
            with transaction.atomic():
                if options["clear"]:
                    deleted, _ = AdministrativeBoundary.objects.filter(
                        boundary_type=boundary_type
                    ).delete()
                    self.stdout.write(
                        f"Deleted {deleted} existing '{boundary_type}' boundaries."
                    )

                existing_ids = set(
                    AdministrativeBoundary.objects.values_list("id", flat=True)
                )

                lm = LayerMapping(
                    AdministrativeBoundary,
                    str(shp_path),
                    mapping,
                    layer=layer_key,
                    transform=True,
                    encoding=options["encoding"],
                    transaction_mode="autocommit",
                )
                lm.save(strict=True, verbose=options["verbosity"] > 1)

                # LayerMapping can only map shapefile fields, so set boundary_type afterwards.
                created = AdministrativeBoundary.objects.exclude(id__in=existing_ids)
                count = created.update(boundary_type=boundary_type)
        except LayerMapError as exc:
            raise CommandError(f"LayerMapping error: {exc}")

        self.stdout.write(
            self.style.SUCCESS(
                f"Loaded {count} '{boundary_type}' boundaries from {shp_path.name}."
            )
        )
