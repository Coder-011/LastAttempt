[app]

title = ConnekTor
package.name = connektor
package.domain = org.connektor

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,json

version = 4.0.0
requirements = python3,kivy==2.3.0,kivymd==0.104.2,requests==2.31.0,urllib3==2.1.0

orientation = portrait
osx.python_version = 3
osx.kivy_version = 2.1.0

fullscreen = 1
android.accept_sdk_license = True
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE,CHANGE_WIFI_MULTICAST_STATE
android.api = 34
android.minapi = 24
android.ndk = 25c
android.sdk = 34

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
