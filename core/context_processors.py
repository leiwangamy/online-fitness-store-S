"""
Context processors for core app (single-seller store).
"""
from .models import AdminSettings


def _default_admin_settings():
    class DefaultAdminSettings:
        show_membership_functions = False
    return DefaultAdminSettings()


def admin_settings(request):
    """Add admin settings to template context (for admin header visibility)."""
    try:
        admin_settings_obj = AdminSettings.get_instance()
        return {"admin_settings": admin_settings_obj}
    except Exception:
        return {"admin_settings": _default_admin_settings()}
