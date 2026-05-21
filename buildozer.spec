[app]

title = ConnekTor
package.name = connektor
package.domain = org.connektor

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,json

version = 4.0.0
requirements = python3,kivy,kivymd,requests,urllib3

orientation = portrait
osx.python_version = 3
osx.kivy_version = 2.1.0

fullscreen = 1
android.accept_sdk_license = True
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE,CHANGE_WIFI_MULTICAST_STATE
android.api = 30
android.minapi = 21
android.ndk = 25b
android.sdk = 30

android.allow_backup = True
android.archs = arm64-v8a, armeabi-v7a

android.icon = assets/icon.png
android.presplash = assets/splash.png

android.add_src = assets/fonts/

log_level = 2
warn_on_root = 0

[buildozer]

log_level = 2
warn_on_root = 0
