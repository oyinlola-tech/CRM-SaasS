# iOS

**Status: SCAFFOLDED** — SwiftUI app sources, Swift Package Manager test target, and XcodeGen project spec exist. This Linux host lacks Xcode and cannot compile or sign the iOS app. On macOS run `brew install xcodegen swiftformat swiftlint`, `xcodegen generate`, then `xcodebuild test -scheme CRMPlatform -destination 'platform=iOS Simulator,name=iPhone 17'`.

GRDB is pinned through Swift Package Manager. Keychain and URLSession boundaries are present. APNs registration, widgets, and App Intents remain unconfigured until the product permission model is approved.
