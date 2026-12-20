from django.apps import AppConfig
from django.core.checks import register


class Q2EmailBackendConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "django_q2_email_backend"
    label = "q2_email_backend"

    def ready(self) -> None:
        from .checks import check_using_options

        register(check_using_options)
