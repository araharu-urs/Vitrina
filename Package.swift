// swift-tools-version: 6.0

import PackageDescription

let package = Package(
    name: "Vitrina",
    platforms: [
        .iOS(.v15)
    ],
    products: [
        .library(name: "Vitrina", targets: ["Vitrina"]),
        .library(name: "VitrinaRecorder", targets: ["VitrinaRecorder"])
    ],
    targets: [
        .target(name: "Vitrina"),
        .target(name: "VitrinaRecorder", dependencies: ["Vitrina"])
    ],
    swiftLanguageModes: [.v6]
)
