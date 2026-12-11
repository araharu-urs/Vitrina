/// Group a component appears in within the catalog.
///
/// Use the predefined categories or create your own with a literal: `.vitrina(category: "Cards")`.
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
    static let button: VitrinaCategory = "Buttons"
    static let text: VitrinaCategory = "Text"
    static let input: VitrinaCategory = "Inputs"
    static let container: VitrinaCategory = "Containers"
    static let list: VitrinaCategory = "Lists"
    static let navigation: VitrinaCategory = "Navigation"
    static let feedback: VitrinaCategory = "Feedback"
    static let media: VitrinaCategory = "Media"
    static let login: VitrinaCategory = "Login"
    static let screen: VitrinaCategory = "Screens"
    static let other: VitrinaCategory = "Other"
    /// Used by Vitrina for `#Preview`s without `.vitrina(...)`. The catalog can hide them.
    static let unclassified: VitrinaCategory = "Unclassified"
}
