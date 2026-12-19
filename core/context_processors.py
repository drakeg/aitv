from .models import SystemSettings
from .system_settings import get_system_settings


def operator_branding(request):
    settings = get_system_settings(request)
    theme = settings.brand_theme if settings is not None else SystemSettings.BrandTheme.CLASSIC
    if theme not in SystemSettings.BrandTheme.values:
        theme = SystemSettings.BrandTheme.CLASSIC
    return {
        'site_brand_name': (settings.site_name or 'aitv') if settings is not None else 'aitv',
        'site_brand_theme': theme,
        'site_brand_theme_label': SystemSettings.BrandTheme(theme).label,
        'site_welcome_message': settings.welcome_message if settings is not None else '',
        'site_show_guest_account_links': settings.show_guest_account_links if settings is not None else True,
    }
