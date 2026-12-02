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

#Preview("Campo de texto") {
    VitrinaInputField(label: "Correo", placeholder: "nombre@correo.com", text: .constant("ana@vitrina.mx"))
        .padding()
        .vitrina(category: .input, tags: ["textfield"])
}

// #Vitrina(category: .input, tags: ["securefield", "placeholder"])
#Preview("Campo vacío") {
    VitrinaInputField(label: "Contraseña", placeholder: "Mínimo 8 caracteres", text: .constant(""), isSecure: true)
        .padding()
}
