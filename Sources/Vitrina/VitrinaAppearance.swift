import SwiftUI

/// Apariencia del sistema con la que se captura un componente.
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
