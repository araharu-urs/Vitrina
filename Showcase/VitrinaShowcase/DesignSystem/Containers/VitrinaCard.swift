import SwiftUI
import Vitrina

struct VitrinaCard<Content: View>: View {
    let title: String
    let systemImage: String
    @ViewBuilder let content: Content

    var body: some View {
        VStack(alignment: .leading, spacing: 10) {
            Label(title, systemImage: systemImage)
                .font(.headline)
                .foregroundColor(VitrinaPalette.brand)
            content
                .font(.subheadline)
                .foregroundColor(.secondary)
        }
        .padding(16)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(VitrinaPalette.surface, in: RoundedRectangle(cornerRadius: 18, style: .continuous))
    }
}

#Preview("Card") {
    VitrinaCard(title: "Plan Pro", systemImage: "star.fill") {
        Text("Includes every component, captured in Light and Dark.")
    }
    .padding()
    .vitrina(category: .container, tags: ["card"])
}
