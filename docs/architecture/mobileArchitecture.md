# Mobile architecture

SwiftUI and Jetpack Compose own platform-native UI. Kotlin Multiplatform shares selected networking, models, synchronization, and validation without replacing native rendering or duplicating persistence ownership. SQLite is local/offline data and syncs under explicit conflict rules. Keychain and Android Keystore protect local secrets.
