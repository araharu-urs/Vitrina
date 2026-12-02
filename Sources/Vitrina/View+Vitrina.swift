import SwiftUI

public extension View {
    /// Marca el `#Preview` que lo contiene para publicarlo en el catálogo de Vitrina.
    ///
    /// No altera la vista: `vitrina.py scan` lo lee del código fuente.
    ///
    /// ```swift
    /// #Preview("Primario") {
    ///     PrimaryButton(title: "Continuar")
    ///         .vitrina(category: .button, tags: ["cta"])
    /// }
    /// ```
    func vitrina(
        category: VitrinaCategory,
        tags: [String] = [],
        appearances: [VitrinaAppearance] = VitrinaAppearance.allCases,
        layout: VitrinaLayout = .sizeThatFits
    ) -> some View {
        self
    }
}
