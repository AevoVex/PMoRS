from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('posts', '0003_alter_post_options_follow'),
    ]

    operations = [
        migrations.AlterField(
            model_name='group',
            name='description',
            field=models.TextField(),
        ),
    ]
