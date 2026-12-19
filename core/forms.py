from django import forms

from .models import SystemSettings


class AccountProfileForm(forms.Form):
    first_name = forms.CharField(max_length=150, required=False, label='First name')
    last_name = forms.CharField(max_length=150, required=False, label='Last name')
    email = forms.EmailField(required=False, label='Email address')


class OperatorGuestSettingsForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Older forms submitted before this field was added preserve their theme.
        self.fields['brand_theme'].required = False

    def clean_brand_theme(self):
        return self.cleaned_data['brand_theme'] or self.instance.brand_theme

    class Meta:
        model = SystemSettings
        fields = (
            'site_name',
            'brand_theme',
            'welcome_message',
            'default_region',
            'show_guest_account_links',
        )
        widgets = {
            'site_name': forms.TextInput(attrs={'class': 'form-control'}),
            'brand_theme': forms.Select(attrs={'class': 'form-select'}),
            'welcome_message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'default_region': forms.Select(attrs={'class': 'form-select'}),
            'show_guest_account_links': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
