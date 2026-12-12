
import os
import json
import globalPluginHandler
import api
import config
import globalVars
import inputCore
import keyboardHandler
import scriptHandler
import ui
import wx

SETTINGS_FILE = "focusCurtainSettings.json"

def _settings_path():
    return os.path.join(globalVars.appArgs.configPath, SETTINGS_FILE)

def _load_settings():
    try:
        with open(_settings_path(), "r", encoding="utf-8") as f:
            data = json.load(f)
        return {
            "enabled": bool(data.get("automationEnabled", True)),
            "all_apps_mode": bool(data.get("allAppsMode", False)),
            "apps": sorted(set(str(x).lower() for x in data.get("apps", []) if isinstance(x, str)))
        }
    except Exception:
        return {"enabled": True, "all_apps_mode": False, "apps": []}

def _save_settings(enabled, apps, all_apps_mode=False):
    try:
        with open(_settings_path(), "w", encoding="utf-8") as f:
            json.dump({"automationEnabled": bool(enabled), "allAppsMode": bool(all_apps_mode), "apps": sorted(set(apps))}, f, indent=2)
    except Exception:
        import logHandler
        logHandler.log.error("Focus Curtain: unable to save settings", exc_info=True)

def _get_curtain_object():
    """Return NVDA's built-in Screen Curtain controller, if initialized."""
    try:
        import screenCurtain
        return screenCurtain.screenCurtain
    except Exception:
        import logHandler
        logHandler.log.error("Focus Curtain: could not access NVDA Screen Curtain API", exc_info=True)
        return None

def _get_curtain_state():
    curtain = _get_curtain_object()
    if curtain is None:
        return None
    try:
        return bool(curtain.enabled)
    except Exception:
        import logHandler
        logHandler.log.error("Focus Curtain: could not read Screen Curtain state", exc_info=True)
        return None

def _set_curtain(enabled):
    """Set curtain state through NVDA's supported Screen Curtain controller."""
    curtain = _get_curtain_object()
    if curtain is None:
        return False
    try:
        current = bool(curtain.enabled)
        if current == bool(enabled):
            return True
        if enabled:
            # Use temporary enable so app-based automation does not persist a
            # global curtain state after NVDA restarts.
            curtain.enable(persist=False)
        else:
            curtain.disable()
        return bool(curtain.enabled) == bool(enabled)
    except Exception:
        import logHandler
        logHandler.log.error("Focus Curtain: direct Screen Curtain API call failed", exc_info=True)
        return False

def _current_app_name(obj=None):
    try:
        if obj is None:
            obj = api.getForegroundObject()
        app_module = getattr(obj, "appModule", None)
        app_name = getattr(app_module, "appName", None)
        if app_name:
            return str(app_name).lower()
    except Exception:
        pass
    try:
        obj = api.getFocusObject()
        app_module = getattr(obj, "appModule", None)
        app_name = getattr(app_module, "appName", None)
        if app_name:
            return str(app_name).lower()
    except Exception:
        pass
    return ""

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    scriptCategory = "Focus Curtain"

    def __init__(self):
        super().__init__()
        settings = _load_settings()
        self.automation_enabled = settings["enabled"]
        self.all_apps_mode = settings["all_apps_mode"]
        self.selected_apps = set(settings["apps"])
        self._last_app = None
        wx.CallAfter(self._apply_current_app)

    def _save(self):
        _save_settings(self.automation_enabled, self.selected_apps, self.all_apps_mode)

    def _apply_current_app(self):
        if not self.automation_enabled:
            return
        app_name = _current_app_name()
        if not app_name or app_name == self._last_app:
            return
        self._last_app = app_name
        should_enable = self.all_apps_mode or app_name in self.selected_apps
        state = _get_curtain_state()
        if state != should_enable:
            if not _set_curtain(should_enable):
                ui.message("Focus Curtain could not change Screen Curtain. Check NVDA's log.")

    def event_gainFocus(self, obj, nextHandler):
        try:
            app_name = _current_app_name(obj)
            if app_name and app_name != self._last_app:
                self._last_app = app_name
                if self.automation_enabled:
                    should_enable = self.all_apps_mode or app_name in self.selected_apps
                    state = _get_curtain_state()
                    if state != should_enable:
                        if not _set_curtain(should_enable):
                            ui.message("Focus Curtain could not change Screen Curtain. Check NVDA's log.")
        except Exception:
            import logHandler
            logHandler.log.error("Focus Curtain: focus-change handling failed", exc_info=True)
        nextHandler()

    @scriptHandler.script(
        description="Add or remove the currently focused application from the saved list.",
        category="Focus Curtain",
        gesture="kb:NVDA+g",
    )
    def script_toggleCurrentApp(self, gesture):
        app_name = _current_app_name()
        if not app_name:
            ui.message("Focus Curtain could not identify the current application.")
            return
        if app_name in self.selected_apps:
            self.selected_apps.remove(app_name)
            action = "removed from"
        else:
            self.selected_apps.add(app_name)
            action = "added to"
        self.automation_enabled = True
        self._save()
        self._last_app = None
        self._apply_current_app()
        ui.message("%s %s Focus Curtain's application list." % (app_name, action))

    @scriptHandler.script(
        description="Toggle Screen Curtain for all applications. Press again to turn it off everywhere and clear per-app selections.",
        category="Focus Curtain",
        gesture="kb:NVDA+h",
    )
    def script_toggleAllApplications(self, gesture):
        if not self.all_apps_mode:
            self.all_apps_mode = True
            self.automation_enabled = True
            self._save()
            self._last_app = None
            if not _set_curtain(True):
                ui.message("Focus Curtain could not turn Screen Curtain on. Check NVDA's log.")
                return
            ui.message("Screen Curtain enabled for all applications. Press Insert+H again to turn it off everywhere.")
        else:
            self.all_apps_mode = False
            self.selected_apps.clear()
            self.automation_enabled = True
            self._save()
            self._last_app = None
            if not _set_curtain(False):
                ui.message("Focus Curtain could not turn Screen Curtain off. Check NVDA's log.")
                return
            ui.message("Screen Curtain turned off for all applications. Per-application selections cleared.")

