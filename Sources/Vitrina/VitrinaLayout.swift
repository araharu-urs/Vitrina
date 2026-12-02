import CoreGraphics

/// Tamaño del lienzo con el que se captura un componente.
public enum VitrinaLayout: Hashable, Sendable {
    /// El tamaño que el componente pide, con el ancho del dispositivo como límite.
    case sizeThatFits
    /// La pantalla completa del simulador. Ideal para pantallas y flujos.
    case device
    /// Un tamaño exacto en puntos.
    case fixed(width: CGFloat, height: CGFloat)
}
