from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings


def assign_missing_authors(apps, schema_editor):
    Post = apps.get_model('posts', 'Post')
    User = apps.get_model('auth', 'User')
    default_user = User.objects.order_by('id').first()

    if default_user is None:
        return

    Post.objects.filter(user__isnull=True).update(user=default_user)


class Migration(migrations.Migration):

    dependencies = [
        ('posts', '0006_remove_like_like_count'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(assign_missing_authors, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='post',
            name='user',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL),
        ),
    ]
