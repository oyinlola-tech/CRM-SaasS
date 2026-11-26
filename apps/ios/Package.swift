// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "CRMPlatformApp",
    platforms: [.iOS(.v17)],
    products: [.library(name: "CRMPlatformApp", targets: ["CRMPlatformApp"])],
    dependencies: [.package(url: "https://github.com/groue/GRDB.swift.git", exact: "7.12.0")],
    targets: [
        .target(name: "CRMPlatformApp", dependencies: [.product(name: "GRDB", package: "GRDB.swift")]),
        .testTarget(name: "CRMPlatformAppTests", dependencies: ["CRMPlatformApp"])
    ]
)
