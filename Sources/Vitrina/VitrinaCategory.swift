/// Grupo en el que aparece un componente dentro del catálogo.
///
/// Usa las categorías predefinidas o crea una propia con un literal: `.vitrina(category: "Tarjetas")`.
public struct VitrinaCategory: RawRepresentable, Hashable, Sendable, ExpressibleByStringLiteral {
    public let rawValue: String

    public init(rawValue: String) {
        self.rawValue = rawValue
    }

    public init(stringLiteral value: String) {
        self.rawValue = value
    }
}

public extension VitrinaCategory {
    static let button: VitrinaCategory = "Botones"
    static let text: VitrinaCategory = "Texto"
    static let input: VitrinaCategory = "Entradas"
    static let container: VitrinaCategory = "Contenedores"
    static let list: VitrinaCategory = "Listas"
    static let navigation: VitrinaCategory = "Navegación"
    static let feedback: VitrinaCategory = "Feedback"
    static let media: VitrinaCategory = "Media"
    static let login: VitrinaCategory = "Login"
    static let screen: VitrinaCategory = "Pantallas"
    static let other: VitrinaCategory = "Otros"
    /// La usa Vitrina para los `#Preview` sin `.vitrina(...)`. El catálogo permite ocultarlos.
    static let unclassified: VitrinaCategory = "Sin clasificar"
}
