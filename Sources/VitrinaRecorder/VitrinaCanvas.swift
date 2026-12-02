import SwiftUI
import UIKit
import Vitrina

@MainActor
struct VitrinaCanvas {
    let screen: CGSize

    func size(for layout: VitrinaLayout, host: UIHostingController<AnyView>) -> CGSize {
        switch layout {
        case .device:
            screen
        case let .fixed(width, height):
            CGSize(width: width, height: height)
        case .sizeThatFits:
            fittingSize(of: host)
        }
    }

    private func fittingSize(of host: UIHostingController<AnyView>) -> CGSize {
        let proposal = CGSize(width: screen.width, height: .greatestFiniteMagnitude)
        let fitting = host.sizeThatFits(in: proposal)
        return CGSize(
            width: clamp(fitting.width, to: screen.width),
            height: clamp(fitting.height, to: screen.height)
        )
    }

    private func clamp(_ value: CGFloat, to limit: CGFloat) -> CGFloat {
        guard value.isFinite, value > 0 else { return limit }
        return min(value, limit).rounded(.up)
    }
}
