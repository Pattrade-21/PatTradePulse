[app]
title = PatTrade Pulse
package.name = pattradepulse
package.domain = org.pattradeai
source.dir = .
source.include_exts = py,png,jpg,kv,json
version = 1.0.0

requirements = python3,kivy,requests

orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 36
android.minapi = 24
android.ndk = 28b
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
