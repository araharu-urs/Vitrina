import SwiftUI

/// Un preview listo para capturarse. `vitrina.py scan` genera estas entradas en `VitrinaGenerated.swift`.
public struct VitrinaEntry: Identifiable, Sendable {
    public let id: String
    public let name: String
    public let file: String
    public let line: Int
    public let metadata: VitrinaMetadata
    private let content: @MainActor @Sendable () -> AnyView

    public init<Content: View>(
        id: String,
        name: String,
        file: String,
        line: Int,
        metadata: VitrinaMetadata,
        @ViewBuilder content: @escaping @MainActor @Sendable () -> Content
    ) {
        self.id = id
        self.name = name
        self.file = file
        self.line = line
        self.metadata = metadata
        self.content = { AnyView(content()) }
    }

    @MainActor
    public func makeView() -> AnyView {
        content()
    }
}
