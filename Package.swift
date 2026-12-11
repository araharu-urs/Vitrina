// swift-tools-version: 6.0

import PackageDescription

let package = Package(
    name: "Vitrina",
    platforms: [
        .iOS(.v15)
    ],
    products: [
        .library(name: "Vitrina", targets: ["Vitrina"]),
        .library(name: "VitrinaRecorder", targets: ["VitrinaRecorder"]),
        .plugin(name: "VitrinaPlugin", targets: ["VitrinaPlugin"])
    ],
    targets: [
        .target(name: "Vitrina"),
        .target(name: "VitrinaRecorder", dependencies: ["Vitrina"]),
        .plugin(
            name: "VitrinaPlugin",
            capability: .command(
                intent: .custom(verb: "vitrina", description: "Generates and captures the Vitrina component catalog"),
                permissions: [
                    .writeToPackageDirectory(reason: "Vitrina writes VitrinaGenerated.swift, the vitrina script and the .vitrina folder")
                ]
            )
        )
    ],
    swiftLanguageModes: [.v6]
)
