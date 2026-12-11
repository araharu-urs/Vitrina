import SwiftUI
import Vitrina

struct VitrinaBanner: View {
    let message: String
    var systemImage = "checkmark.seal.fill"

    var body: some View {
        HStack(spacing: 12) {
            Image(systemName: systemImage)
                .font(.title3)
                .foregroundColor(VitrinaPalette.brand)
            Text(message)
                .font(.subheadline.weight(.medium))
            Spacer(minLength: 0)
        }
        .padding(14)
        .background(.ultraThinMaterial, in: Capsule())
    }
}

#Preview("Night banner") {
    VitrinaBanner(message: "Catalog updated")
        .padding()
        .vitrina(category: .feedback, tags: ["dark-only"], appearances: [.dark])
}
