import SwiftUI

/// System appearance a component is captured in.
public enum VitrinaAppearance: String, CaseIterable, Hashable, Sendable {
    case light
    case dark

    public var colorScheme: ColorScheme {
        switch self {
        case .light: .light
        case .dark: .dark
        }
    }
}
