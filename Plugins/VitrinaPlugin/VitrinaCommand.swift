import Foundation
import PackagePlugin

struct VitrinaCommand {
    private static let defaultCommand = "scan"
    private static let python = URL(fileURLWithPath: "/usr/bin/python3")
    private static let script = URL(fileURLWithPath: #filePath)
        .deletingLastPathComponent()
        .deletingLastPathComponent()
        .deletingLastPathComponent()
        .appendingPathComponent("Tools/vitrina.py")

    let arguments: [String]

    init(arguments: [String]) {
        var extractor = ArgumentExtractor(arguments)
        _ = extractor.extractOption(named: "target")
        let remaining = extractor.remainingArguments
        self.arguments = remaining.isEmpty ? [Self.defaultCommand] : remaining
    }

    func run(in directory: URL) throws {
        let process = Process()
        process.executableURL = Self.python
        process.arguments = [Self.script.path] + pathArguments(in: directory) + arguments
        process.currentDirectoryURL = directory
        process.environment = ProcessInfo.processInfo.environment.merging(["PYTHONDONTWRITEBYTECODE": "1"]) { _, new in new }
        try process.run()
        process.waitUntilExit()
        guard process.terminationStatus == 0 else {
            throw VitrinaPluginError.commandFailed(arguments.joined(separator: " "), process.terminationStatus)
        }
    }

    private func pathArguments(in directory: URL) -> [String] {
        guard !arguments.contains("--path") else { return [] }
        return ["--path", directory.path]
    }
}
