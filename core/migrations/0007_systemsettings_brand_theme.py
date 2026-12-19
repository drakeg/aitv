from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0006_systemsettings_show_guest_account_links'),
    ]

    operations = [
        migrations.AddField(
            model_name='systemsettings',
            name='brand_theme',
            field=models.CharField(
                choices=[('classic', 'Classic red'), ('coastal', 'Coastal blue'), ('woodland', 'Woodland green')],
                default='classic',
                help_text='Choose a preset accent palette for the guest and operator interface.',
                max_length=12,
            ),
        ),
    ]
