[app]

# -----------------------------------------------------------------
# App Information
# -----------------------------------------------------------------

title = FoodAI Dataset Builder
package.name = foodaidatasetbuilder
package.domain = com.foodai

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,json,atlas,ttf,db,sqlite
source.include_patterns = assets/**,dataset/*,database/*,images/*

version = 1.0.0

requirements = python3,kivy==2.3.1,https://github.com/kivymd/KivyMD/archive/master.zip,pillow,requests,urllib3,certifi,idna,charset-normalizer,plyer

orientation = portrait
fullscreen = 0

# -----------------------------------------------------------------
# Android
# -----------------------------------------------------------------

android.api = 34
android.minapi = 24
android.ndk = 25b

android.archs = arm64-v8a

android.allow_backup = True

android.accept_sdk_license = True

android.permissions = CAMERA,INTERNET,READ_MEDIA_IMAGES,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

android.enable_androidx = True

android.presplash_color = #121212

# Android assets
icon.filename = assets/icons/icon.png
presplash.filename = assets/presplash.png

# -----------------------------------------------------------------
# Build
# -----------------------------------------------------------------

p4a.branch = master

log_level = 2

warn_on_root = 1

# -----------------------------------------------------------------
# Excluded Files
# -----------------------------------------------------------------

source.exclude_dirs = .git,.github,__pycache__,build,bin,venv,.idea,.vscode,tests

source.exclude_patterns = *.pyc,*.pyo,*.git,*.log

[buildozer]

log_level = 2

warn_on_root = 1

