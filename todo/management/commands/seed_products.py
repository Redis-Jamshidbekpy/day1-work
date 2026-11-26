
from django.core.management.base import BaseCommand
from faker import Faker

from todo.models import Product


class Command(BaseCommand):
    help = "Generate fake products"

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=1000,
            help="Number of products to create",
        )

    def handle(self, *args, **options):
        fake = Faker()

        count = options["count"]

        products = []

        for _ in range(count):
            products.append(
                Product(
                    name=fake.catch_phrase(),
                    description=fake.text(max_nb_chars=300),
                    price=round(
                        fake.pyfloat(
                            min_value=10,
                            max_value=10000,
                            right_digits=2,
                        ),
                        2,
                    ),
                )
            )

        Product.objects.bulk_create(
            products,
            batch_size=1000,
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"{count} products successfully created!"
            )
        )
