from kivy.uix.screenmanager import Screen
from kivy.animation import Animation
from kivy.app import App
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton, MDRaisedButton
from core.storage import save_data
from theme.colors import get_accent, ACCENT_THEMES, DEFAULT_ACCENT

class SettingsScreen(Screen):

    _dialog = None

    def on_enter(self):
        self._apply_accent()
        self._update_theme_label()

    def _apply_accent(self):
        app = App.get_running_app()
        theme = get_accent(app.app_data.get('accent_theme', DEFAULT_ACCENT))
        if hasattr(self.ids, 'autoconnect_section_label'):
            self.ids.autoconnect_section_label.color = theme['rgba']
        if hasattr(self.ids, 'theme_section_label'):
            self.ids.theme_section_label.color = theme['rgba']

    def _update_theme_label(self):
        app = App.get_running_app()
        key = app.app_data.get('accent_theme', DEFAULT_ACCENT)
        theme = get_accent(key)
        if hasattr(self.ids, 'current_theme_label'):
            self.ids.current_theme_label.text = f'Current theme: {theme["name"]}'

    def on_auto_toggle_changed(self, value):
        app = App.get_running_app()
        if value and not app.app_data.get('auto_login_confirmed', False):
            self._show_confirm_dialog()
            return
        app.app_data['auto_login'] = value
        save_data(app.app_data)

    def _show_confirm_dialog(self):
        app = App.get_running_app()
        theme = get_accent(app.app_data.get('accent_theme', DEFAULT_ACCENT))
        if self._dialog:
            self._dialog.dismiss()
        self._dialog = MDDialog(
            title='Enable Auto Connect?',
            text='ConnekTor will automatically connect to campus portal.',
            buttons=[
                MDFlatButton(text='CANCEL', text_color=theme['rgba'], on_release=lambda x: self._dialog.dismiss()),
                MDRaisedButton(text='ENABLE', md_bg_color=theme['rgba'],
                               on_release=lambda x: self._confirm_auto_login()),
            ],
        )
        self._dialog.open()

    def _confirm_auto_login(self):
        app = App.get_running_app()
        app.app_data['auto_login'] = True
        app.app_data['auto_login_confirmed'] = True
        save_data(app.app_data)
        if hasattr(self.ids, 'auto_toggle'):
            self.ids.auto_toggle.active = True
        if self._dialog:
            self._dialog.dismiss()

    def on_theme_select(self, key):
        app = App.get_running_app()
        app.app_data['accent_theme'] = key
        save_data(app.app_data)
        self._apply_accent()
        self._update_theme_label()
