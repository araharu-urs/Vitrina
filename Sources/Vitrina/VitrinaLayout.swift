import CoreGraphics

/// Canvas size a component is captured with.
public enum VitrinaLayout: Hashable, Sendable {
    /// The size the component asks for, capped at the device width.
    case sizeThatFits
    /// The full simulator screen. Best for screens and flows.
    case device
    /// An exact size in points.
    case fixed(width: CGFloat, height: CGFloat)
}
