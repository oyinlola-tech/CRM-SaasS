dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
  }
  versionCatalogs { create("libs") { from(files("../../apps/android/gradle/libs.versions.toml")) } }
}
