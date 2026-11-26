#!/usr/bin/env bash
set -u
status=0
if [[ -z "${JAVA_HOME:-}" && "$(uname -s)" == "Linux" ]]; then
  java21="$(find /usr/lib/jvm -maxdepth 1 -type d -name 'java-21*' -print -quit 2>/dev/null || true)"
  if [[ -n "$java21" ]]; then export JAVA_HOME="$java21"; export PATH="$JAVA_HOME/bin:$PATH"; fi
fi
if [[ -x apps/android/gradlew ]]; then
  (cd apps/android && ./gradlew :app:assembleDebug :app:testDebugUnitTest :app:lintDebug) || status=1
else
  echo "Android build unavailable: Gradle wrapper is missing." >&2
  status=2
fi
if [[ "$(uname -s)" == "Darwin" ]] && command -v xcodebuild >/dev/null 2>&1; then
  (cd apps/ios && xcodegen generate && xcodebuild test -scheme CRMPlatform -destination 'platform=iOS Simulator,name=iPhone 17,OS=latest') || status=1
else
  echo "iOS build unavailable: use macOS with Xcode and XcodeGen." >&2
  status=2
fi
exit "$status"
