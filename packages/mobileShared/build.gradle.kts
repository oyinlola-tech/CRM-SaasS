plugins {
  alias(libs.plugins.kotlin.multiplatform)
  alias(libs.plugins.kotlin.serialization)
  id("com.android.library")
  alias(libs.plugins.detekt)
  alias(libs.plugins.ktlint)
}
kotlin {
  androidTarget()
  listOf(iosArm64(), iosSimulatorArm64()).forEach { target -> target.binaries.framework { baseName = "CrmMobileShared" } }
  sourceSets {
    commonMain.dependencies { implementation(libs.kotlinx.serialization.json) }
    commonTest.dependencies { implementation(kotlin("test")) }
  }
}
android {
  namespace = "com.ansofra.crm.shared"
  compileSdk = 36
}
