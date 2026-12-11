import SwiftUI
import Vitrina

struct VitrinaButton: View {
    enum Style {
        case primary
        case secondary
    }

    let title: String
    var style: Style = .primary
    var action: () -> Void = {}

    var body: some View {
        Button(action: action) {
            Text(title)
                .font(.headline)
                .frame(maxWidth: .infinity)
                .padding(.vertical, 14)
                .foregroundColor(style == .primary ? .white : VitrinaPalette.brand)
                .background(background)
        }
        .buttonStyle(.plain)
    }

    @ViewBuilder
    private var background: some View {
        let shape = RoundedRectangle(cornerRadius: 14, style: .continuous)
        switch style {
        case .primary:
            shape.fill(VitrinaPalette.brand)
        case .secondary:
            shape.strokeBorder(VitrinaPalette.brand, lineWidth: 1.5)
        }
    }
}

#Preview("Primary") {
    VitrinaButton(title: "Continue")
        .padding()
        .vitrina(category: .button, tags: ["cta", "primary"])
}

// #Vitrina(category: .button, tags: ["secondary"])
#Preview("Secondary") {
    VitrinaButton(title: "Not now", style: .secondary)
        .padding()
}
