# Generated manually for API Key authentication

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_employeepunch'),
    ]

    operations = [
        migrations.CreateModel(
            name='APIKey',
            fields=[
                ('key', models.CharField(editable=False, max_length=64, primary_key=True, serialize=False, unique=True)),
                ('name', models.CharField(help_text='Descriptive name for this API key', max_length=100)),
                ('description', models.TextField(blank=True, help_text='Purpose or application using this key')),
                ('is_active', models.BooleanField(default=True, help_text='Key can be used for authentication')),
                ('is_read_only', models.BooleanField(default=True, help_text='Key has read-only access')),
                ('allowed_endpoints', models.JSONField(blank=True, default=list, help_text='List of allowed endpoint patterns. Empty = all endpoints allowed')),
                ('rate_limit_per_hour', models.IntegerField(default=10000, help_text='Maximum requests per hour for this key')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('created_by', models.CharField(blank=True, help_text='Who created this key', max_length=100)),
                ('last_used_at', models.DateTimeField(blank=True, null=True)),
                ('total_requests', models.BigIntegerField(default=0)),
                ('expires_at', models.DateTimeField(blank=True, help_text='Optional expiration date for this key', null=True)),
            ],
            options={
                'verbose_name': 'API Key',
                'verbose_name_plural': 'API Keys',
                'db_table': 'api_keys',
                'ordering': ['-created_at'],
                'indexes': [
                    models.Index(fields=['is_active', 'expires_at'], name='api_keys_is_acti_e34982_idx'),
                    models.Index(fields=['last_used_at'], name='api_keys_last_us_b97ab0_idx'),
                ],
            },
        ),
        migrations.CreateModel(
            name='APIKeyUsageLog',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('timestamp', models.DateTimeField(auto_now_add=True, db_index=True)),
                ('endpoint', models.CharField(max_length=255)),
                ('method', models.CharField(max_length=10)),
                ('ip_address', models.GenericIPAddressField(blank=True, null=True)),
                ('user_agent', models.TextField(blank=True)),
                ('status_code', models.IntegerField()),
                ('response_time_ms', models.IntegerField(help_text='Response time in milliseconds')),
                ('query_params', models.JSONField(blank=True, default=dict)),
                ('error_message', models.TextField(blank=True)),
                ('api_key', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='usage_logs', to='core.apikey')),
            ],
            options={
                'verbose_name': 'API Key Usage Log',
                'verbose_name_plural': 'API Key Usage Logs',
                'db_table': 'api_key_usage_logs',
                'ordering': ['-timestamp'],
                'indexes': [
                    models.Index(fields=['api_key', '-timestamp'], name='api_key_usa_api_key_c6f8f7_idx'),
                    models.Index(fields=['endpoint', '-timestamp'], name='api_key_usa_endpoin_9d4c22_idx'),
                    models.Index(fields=['status_code'], name='api_key_usa_status__8a2f5e_idx'),
                ],
            },
        ),
    ]
