from kivy.uix.screenmanager import Screen
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.app import App
from core.login import perform_login
from theme.colors import get_accent, STATUS_CONNECTED, STATUS_FAILED, STATUS_WAITING, STATUS_IDLE

class HomeScreen(Screen):

    def on_enter(self):
        self._refresh_profile_card()
        self._apply_accent()
        self._start_idle_pulse()

    def on_leave(self):
        self._stop_pulse()

    def _apply_accent(self):
        app = App.get_running_app()
        theme = get_accent(app.app_data.get('accent_theme', 'cyan'))
        if hasattr(self.ids, 'title_label'):
            self.ids.title_label.color = theme['rgba']

    def _refresh_profile_card(self):
        app = App.get_running_app()
        idx = app.app_data.get('active_profile', 0)
        prof = app.app_data['profiles'][idx]
        if hasattr(self.ids, 'profile_name_label'):
            self.ids.profile_name_label.text = prof.get('name') or f'Profile {idx+1}'

    def on_profile_card_tap(self):
        app = App.get_running_app()
        idx = (app.app_data.get('active_profile', 0) + 1) % 3
        app.app_data['active_profile'] = idx
        from core.storage import save_data
        save_data(app.app_data)
        self._refresh_profile_card()

    def on_connect_press(self):
        app = App.get_running_app()
        idx = app.app_data.get('active_profile', 0)
        prof = app.app_data['profiles'][idx]

        if not prof.get('username') or not prof.get('password'):
            Clock.schedule_once(lambda dt: self._apply_result('error', 'NO CREDENTIALS'), 0)
            return

        self._set_status('connecting', 'CONNECTING...')
        self._start_connect_pulse()

        def _safe_callback(status, message):
            Clock.schedule_once(lambda dt: self._apply_result(status, message), 0)

        perform_login(prof['username'], prof['password'], _safe_callback)

    def _apply_result(self, status: str, message: str):
        self._stop_pulse()
        self._set_status(status, message)

    def _set_status(self, status: str, message: str):
        if not hasattr(self.ids, 'status_label'):
            return
        self.ids.status_label.text = message
        color_map = {
            'connected': STATUS_CONNECTED,
            'failed': STATUS_FAILED,
            'error': STATUS_FAILED,
            'connecting': STATUS_WAITING,
        }
        accent_color = color_map.get(status, STATUS_IDLE)
        if hasattr(self.ids, 'status_label'):
            self.ids.status_label.color = accent_color

    def _start_idle_pulse(self):
        if not hasattr(self.ids, 'connect_outer_glow'):
            return
        glow = self.ids.connect_outer_glow
        self._idle_anim = (Animation(opacity=0.3, duration=1.5) + Animation(opacity=1.0, duration=1.5))
        self._idle_anim.repeat = True
        self._idle_anim.start(glow)

    def _start_connect_pulse(self):
        self._stop_pulse()
        if not hasattr(self.ids, 'connect_outer_glow'):
            return
        glow = self.ids.connect_outer_glow
        self._connect_anim = (Animation(opacity=0.15, duration=0.4) + Animation(opacity=0.9, duration=0.4))
        self._connect_anim.repeat = True
        self._connect_anim.start(glow)

    def _stop_pulse(self):
        for attr in ['_idle_anim', '_connect_anim']:
            anim = getattr(self, attr, None)
            if anim and hasattr(self.ids, 'connect_outer_glow'):
                anim.stop(self.ids.connect_outer_glow)
        if hasattr(self.ids, 'connect_outer_glow'):
            self.ids.connect_outer_glow.opacity = 1.0
