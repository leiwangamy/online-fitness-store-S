# Generated manually for product alert_email

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("products", "0007_product_is_featured"),
    ]

    operations = [
        migrations.AddField(
            model_name="product",
            name="alert_email",
            field=models.EmailField(
                blank=True,
                help_text="Optional. This address receives an email when the product is included in an order.",
                max_length=254,
                null=True,
            ),
        ),
    ]
