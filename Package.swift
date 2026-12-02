// swift-tools-version: 6.0

import CompilerPluginSupport
import PackageDescription

let package = Package(
    name: "Vitrina",
    platforms: [
        .iOS(.v15),
        .macOS(.v10_15)
    ],
    products: [
        .library(name: "Vitrina", targets: ["Vitrina"]),
        .library(name: "VitrinaRecorder", targets: ["VitrinaRecorder"])
    ],
    dependencies: [
        .package(url: "https://github.com/swiftlang/swift-syntax.git", "600.0.0"..<"700.0.0")
    ],
    targets: [
        .macro(
            name: "VitrinaMacros",
            dependencies: [
                .product(name: "SwiftSyntaxMacros", package: "swift-syntax"),
                .product(name: "SwiftCompilerPlugin", package: "swift-syntax")
            ]
        ),
        .target(name: "Vitrina", dependencies: ["VitrinaMacros"]),
        .target(name: "VitrinaRecorder", dependencies: ["Vitrina"])
    ],
    swiftLanguageModes: [.v6]
)
