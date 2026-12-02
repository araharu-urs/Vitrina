/// Datos con los que un preview se publica en el catálogo.
public struct VitrinaMetadata: Hashable, Sendable {
    public let category: VitrinaCategory
    public let tags: [String]
    public let appearances: [VitrinaAppearance]
    public let layout: VitrinaLayout

    public init(
        category: VitrinaCategory,
        tags: [String] = [],
        appearances: [VitrinaAppearance] = VitrinaAppearance.allCases,
        layout: VitrinaLayout = .sizeThatFits
    ) {
        self.category = category
        self.tags = tags
        self.appearances = appearances
        self.layout = layout
    }
}
