pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement { repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS); repositories { google(); mavenCentral() } }
rootProject.name = "crm-android"
include(":app", ":mobileShared")
project(":mobileShared").projectDir = file("../../packages/mobileShared")
