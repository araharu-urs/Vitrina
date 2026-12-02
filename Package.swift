// swift-tools-version: 6.3

import PackageDescription

let package = Package(
    name: "Vitrina",
    platforms: [
        .iOS(.v17)
    ],
    products: [
        .library(
            name: "Vitrina",
            targets: ["Vitrina"]
        )
    ],
    targets: [
        .target(
            name: "Vitrina"
        )
    ],
    swiftLanguageModes: [.v6]
)
