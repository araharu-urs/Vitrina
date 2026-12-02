import SwiftUI
import UIKit
import Vitrina

@MainActor
struct VitrinaRenderer {
    private let settleInterval: TimeInterval = 0.15

    func render(_ entry: VitrinaEntry, in appearance: VitrinaAppearance) throws -> VitrinaSnapshot {
        let scene = try windowScene()
        let window = UIWindow(windowScene: scene)
        window.overrideUserInterfaceStyle = appearance.userInterfaceStyle

        let host = UIHostingController(rootView: entry.makeView())
        host.view.backgroundColor = .systemBackground
        if entry.metadata.layout != .device {
            ignoreSafeArea(of: host)
        }

        let size = VitrinaCanvas(screen: scene.screen.bounds.size).size(for: entry.metadata.layout, host: host)
        window.frame = CGRect(origin: .zero, size: size)
        window.rootViewController = host
        window.isHidden = false
        host.view.layoutIfNeeded()
        settle()

        let format = UIGraphicsImageRendererFormat(for: window.traitCollection)
        let png = UIGraphicsImageRenderer(bounds: window.bounds, format: format).pngData { _ in
            window.drawHierarchy(in: window.bounds, afterScreenUpdates: true)
        }

        window.isHidden = true
        window.rootViewController = nil
        return VitrinaSnapshot(appearance: appearance, png: png, size: size)
    }

    private func windowScene() throws -> UIWindowScene {
        let scenes = UIApplication.shared.connectedScenes.compactMap { $0 as? UIWindowScene }
        guard let scene = scenes.first else {
            throw VitrinaRecorderError.missingWindowScene
        }
        return scene
    }

    private func ignoreSafeArea(of host: UIHostingController<AnyView>) {
        if #available(iOS 16.4, *) {
            host.safeAreaRegions = []
        } else {
            host.rootView = AnyView(host.rootView.ignoresSafeArea())
        }
    }

    private func settle() {
        RunLoop.main.run(until: Date(timeIntervalSinceNow: settleInterval))
    }
}
