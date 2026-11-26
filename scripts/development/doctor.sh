#!/usr/bin/env bash
set -u
missing=0
for tool in git go cargo rustc uv python3 node pnpm docker mix; do
  if command -v "$tool" >/dev/null 2>&1; then
    if [[ "$tool" == go ]]; then version="$(go version 2>/dev/null | head -n 1)"; else version="$("$tool" --version 2>/dev/null | head -n 1)"; fi
    printf '%-10s %s\n' "$tool" "$version"
  else
    printf '%-10s MISSING\n' "$tool"
    missing=1
  fi
done
for tool in xcodebuild adb; do
  if command -v "$tool" >/dev/null 2>&1; then printf '%-10s %s\n' "$tool" "$("$tool" --version 2>/dev/null | head -n 1)"; else printf '%-10s unavailable (platform/toolchain-specific)\n' "$tool"; fi
done
if [[ -x tools/bazel ]]; then printf '%-10s available via wrapper (version %s)\n' bazel "$(cat .bazelversion)"; else printf '%-10s unavailable (Bazelisk wrapper missing)\n' bazel; fi
if buf_version="$(tools/buf --version 2>/dev/null)"; then printf '%-10s %s\n' buf "$buf_version"; else printf '%-10s unavailable (run make bootstrap)\n' buf; fi
docker compose version || missing=1
if [[ "$(uname -s)" != "Darwin" ]]; then printf '%-10s unavailable: iOS builds require macOS and Xcode\n' ios; fi
exit "$missing"
