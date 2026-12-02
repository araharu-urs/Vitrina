/// Marca el `#Preview` que sigue inmediatamente para publicarlo en el catálogo de Vitrina.
///
/// Es la alternativa a `.vitrina(...)`; acepta los mismos argumentos y no genera código.
///
/// ```swift
/// #Vitrina(category: .button, tags: ["cta"])
/// #Preview("Primario") {
///     PrimaryButton(title: "Continuar")
/// }
/// ```
@freestanding(declaration)
public macro Vitrina(
    category: VitrinaCategory,
    tags: [String] = [],
    appearances: [VitrinaAppearance] = VitrinaAppearance.allCases,
    layout: VitrinaLayout = .sizeThatFits
) = #externalMacro(module: "VitrinaMacros", type: "VitrinaMacro")
