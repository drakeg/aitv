undefined
    def test_operator_can_save_palette_and_older_form_preserves_it(self):
        settings = SystemSettings.load()
        self.staff.user_permissions.add(Permission.objects.get(codename='change_systemsettings'))
        self.client.force_login(self.staff)
        data = {
            'action': 'guest_settings',
            'site_name': 'Guest TV',
            'welcome_message': '',
            'default_region': 'US',
            'brand_theme': 'woodland',
            'show_guest_account_links': 'on',
        }
        response = self.client.post(reverse('operator_dashboard'), data)
        self.assertRedirects(response, reverse('operator_dashboard'))
        settings.refresh_from_db()
        self.assertEqual(settings.brand_theme, 'woodland')
        self.assertContains(self.client.get(reverse('operator_dashboard')), 'Woodland green')
        del data['brand_theme']
        self.assertRedirects(self.client.post(reverse('operator_dashboard'), data), reverse('operator_dashboard'))
        settings.refresh_from_db()
        self.assertEqual(settings.brand_theme, 'woodland')

    def test_operator_cannot_save_an_unrecognized_palette(self):
        settings = SystemSettings.load()
        self.staff.user_permissions.add(Permission.objects.get(codename='change_systemsettings'))
        self.client.force_login(self.staff)
        response = self.client.post(reverse('operator_dashboard'), {
            'action': 'guest_settings',
            'site_name': 'Guest TV',
            'welcome_message': '',
            'default_region': 'US',
            'brand_theme': 'bad-theme',
        })
        self.assertContains(response, 'Select a valid choice.')
        settings.refresh_from_db()
        self.assertEqual(settings.brand_theme, 'classic')
