import SwiftUI

public extension View {
    /// Tags the enclosing `#Preview` so it is published in the Vitrina catalog with this category.
    ///
    /// It does not change the view: `vitrina.py scan` reads it from the source code.
    ///
    /// ```swift
    /// #Preview("Primary") {
    ///     PrimaryButton(title: "Continue")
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
