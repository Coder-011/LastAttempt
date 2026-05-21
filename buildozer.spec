[app]

title = ConnekTor
package.name = connektor
package.domain = org.connektor

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,json

version = 4.0.0
requirements = python3,kivy,kivymd,requests,urllib3
# DO NOT pin versions above — let buildozer resolve

orientation = portrait
osx.python_version = 3
osx.kivy_version = 2.1.0

fullscreen = 1
android.accept_sdk_license = True  # MANDATORY for CI
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE,CHANGE_WIFI_MULTICAST_STATE
android.api = 30
android.minapi = 21
android.ndk = 25b
android.sdk = 30

# Leave commented — let buildozer auto-download
# android.ndk_path = 
# android.sdk_path =

android.allow_backup = True
android.archs = arm64-v8a, armeabi-v7a

# Icon and splash (create these if missing)
android.icon = assets/icon.png
android.presplash = assets/splash.png

# Fonts to include
android.add_src = assets/fonts/

log_level = 2  # Verbose logging for debugging
warn_on_root = 0

[buildozer]

log_level = 2
warn_on_root = 0
