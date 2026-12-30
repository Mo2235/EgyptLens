#!/bin/bash
# يتشغل على Colab: bash build_apk.sh  (وملف main.dart في /content)
set -e
cd /content
apt-get -qq update && apt-get -qq install -y openjdk-17-jdk-headless unzip xz-utils > /dev/null
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export ANDROID_HOME=/content/android
export PATH="/content/flutter/bin:$JAVA_HOME/bin:$PATH"

[ -d flutter ] || git clone -q --depth 1 -b stable https://github.com/flutter/flutter.git

SDK=$ANDROID_HOME/cmdline-tools/latest
if [ ! -d $SDK ]; then
  wget -q https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip -O tools.zip
  mkdir -p $ANDROID_HOME/cmdline-tools && unzip -q tools.zip -d $ANDROID_HOME/cmdline-tools
  mv $ANDROID_HOME/cmdline-tools/cmdline-tools $SDK
fi
yes | $SDK/bin/sdkmanager --licenses > /dev/null || true
$SDK/bin/sdkmanager "platform-tools" > /dev/null
flutter config --android-sdk $ANDROID_HOME --jdk-dir $JAVA_HOME > /dev/null

[ -d egyptlens ] || flutter create --platforms android --org com.egyptlens egyptlens
cp main.dart egyptlens/lib/main.dart
rm -rf egyptlens/test
cd egyptlens
flutter pub add http image_picker flutter_tts shared_preferences

M=android/app/src/main/AndroidManifest.xml
grep -q permission.INTERNET $M || sed -i 's|<application|<uses-permission android:name="android.permission.INTERNET"/>\n    <application|' $M
grep -q TTS_SERVICE $M || sed -i 's|<queries>|<queries>\n        <intent><action android:name="android.intent.action.TTS_SERVICE"/></intent>|' $M
sed -i 's|android:label="egyptlens"|android:label="EgyptLens"|' $M

grep -q lintVital android/build.gradle.kts || echo 'subprojects { tasks.configureEach { if (name.startsWith("lintVital")) enabled = false } }' >> android/build.gradle.kts
flutter build apk --release
cp build/app/outputs/flutter-apk/app-release.apk /content/egyptlens.apk
echo "DONE: /content/egyptlens.apk"
