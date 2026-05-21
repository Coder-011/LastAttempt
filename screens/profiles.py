from kivy.uix.screenmanager import Screen
from kivy.animation import Animation
from kivy.app import App
from core.storage import save_data
from theme.colors import get_accent

class ProfilesScreen(Screen):

    current_tab = 0

    def on_enter(self):
        self._load_tab(self.current_tab)
        self._apply_accent()

    def _apply_accent(self):
        app = App.get_running_app()
        theme = get_accent(app.app_data.get('accent_theme', 'cyan'))
        if hasattr(self.ids, 'title_label'):
            self.ids.title_label.color = theme['rgba']
        if hasattr(self.ids, 'save_btn'):
            self.ids.save_btn.md_bg_color = theme['rgba']

    def switch_tab(self, index):
        self._save_current_tab()
        self.current_tab = index
        self._load_tab(index)

    def _load_tab(self, index):
        app = App.get_running_app()
        prof = app.app_data['profiles'][index]
        if hasattr(self.ids, 'profile_name_input'):
            self.ids.profile_name_input.text = prof.get('name', '')
        if hasattr(self.ids, 'username_input'):
            self.ids.username_input.text = prof.get('username', '')
        if hasattr(self.ids, 'password_input'):
            self.ids.password_input.text = prof.get('password', '')

    def _save_current_tab(self):
        app = App.get_running_app()
        prof = app.app_data['profiles'][self.current_tab]
        if hasattr(self.ids, 'profile_name_input'):
            prof['name'] = self.ids.profile_name_input.text.strip()
        if hasattr(self.ids, 'username_input'):
            prof['username'] = self.ids.username_input.text.strip()
        if hasattr(self.ids, 'password_input'):
            prof['password'] = self.ids.password_input.text

    def on_save(self):
        self._save_current_tab()
        save_data(App.get_running_app().app_data)
        if hasattr(self.ids, 'save_feedback_label'):
            lbl = self.ids.save_feedback_label
            lbl.text = 'Saved ✓'
            lbl.opacity = 1
            Animation(opacity=0, duration=1.8).start(lbl)

    def toggle_password_reveal(self):
        if hasattr(self.ids, 'password_input'):
            inp = self.ids.password_input
            inp.password = not inp.password
