import Foundation
import PackagePlugin

@main
struct VitrinaPlugin: CommandPlugin {
    func performCommand(context: PluginContext, arguments: [String]) async throws {
        try VitrinaCommand(arguments: arguments).run(in: context.package.directoryURL)
    }
}

#if canImport(XcodeProjectPlugin)
import XcodeProjectPlugin

extension VitrinaPlugin: XcodeCommandPlugin {
    func performCommand(context: XcodePluginContext, arguments: [String]) throws {
        try VitrinaCommand(arguments: arguments).run(in: context.xcodeProject.directoryURL)
    }
}
#endif
