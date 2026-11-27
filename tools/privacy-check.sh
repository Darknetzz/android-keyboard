#!/bin/sh
# Fails if the manifest requests network access or telemetry/analytics libraries show up.
cd "$(dirname "$0")/.." || exit 1
fail=0
if grep -nE 'android.permission.(INTERNET|ACCESS_NETWORK_STATE|ACCESS_WIFI_STATE)' app/src/main/AndroidManifest.xml; then
  echo "FAIL: network permission in manifest"; fail=1
fi
if grep -nEi 'firebase|crashlytics|sentry|appcenter|google-services|com\.google\.android\.gms|mixpanel|amplitude|bugsnag|acra' app/build.gradle.kts build.gradle.kts; then
  echo "FAIL: telemetry/analytics dependency"; fail=1
fi
[ $fail -eq 0 ] && echo "privacy-check OK"
exit $fail
