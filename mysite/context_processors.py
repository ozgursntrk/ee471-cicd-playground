"""Makes the app version (from the VERSION file) available in every template."""

from pathlib import Path

from django.conf import settings


def app_version(request):
    version_file = Path(settings.BASE_DIR) / "VERSION"
    if version_file.exists():
        version = version_file.read_text(encoding="utf-8").strip()
    else:
        version = "unknown"
    return {"app_version": version}
