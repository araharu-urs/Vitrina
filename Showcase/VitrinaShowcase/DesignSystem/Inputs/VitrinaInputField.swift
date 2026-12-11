import SwiftUI
import Vitrina

struct VitrinaInputField: View {
    let label: String
    let placeholder: String
    @Binding var text: String
    var isSecure = false

    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(label)
                .font(.footnote.weight(.semibold))
                .foregroundColor(.secondary)
            field
                .padding(12)
                .background(VitrinaPalette.surface, in: RoundedRectangle(cornerRadius: 12, style: .continuous))
        }
    }

    @ViewBuilder
    private var field: some View {
        if isSecure {
            SecureField(placeholder, text: $text)
        } else {
            TextField(placeholder, text: $text)
        }
    }
}

#Preview("Text field") {
    VitrinaInputField(label: "Email", placeholder: "name@email.com", text: .constant("ana@vitrina.dev"))
        .padding()
        .vitrina(category: .input, tags: ["textfield"])
}

// #Vitrina(category: .input, tags: ["securefield", "placeholder"])
#Preview("Empty field") {
    VitrinaInputField(label: "Password", placeholder: "At least 8 characters", text: .constant(""), isSecure: true)
        .padding()
}
