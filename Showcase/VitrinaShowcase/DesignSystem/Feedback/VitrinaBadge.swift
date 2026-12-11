import SwiftUI

struct VitrinaBadge: View {
    let text: String

    var body: some View {
        Text(text)
            .font(.caption.weight(.semibold))
            .padding(.horizontal, 10)
            .padding(.vertical, 4)
            .foregroundColor(.white)
            .background(VitrinaPalette.brand, in: Capsule())
    }
}

#Preview("Insignias") {
    HStack {
        VitrinaBadge(text: "Nuevo")
        VitrinaBadge(text: "Pro")
    }
    .padding()
}
