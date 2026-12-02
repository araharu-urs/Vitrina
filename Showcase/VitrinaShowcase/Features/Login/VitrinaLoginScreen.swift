import SwiftUI
import Vitrina

struct VitrinaLoginScreen: View {
    @State private var email = ""
    @State private var password = ""

    var body: some View {
        VStack(spacing: 24) {
            VitrinaHeading(title: "Bienvenido", subtitle: "Inicia sesión para ver el catálogo.")
            VStack(spacing: 16) {
                VitrinaInputField(label: "Correo", placeholder: "nombre@correo.com", text: $email)
                VitrinaInputField(label: "Contraseña", placeholder: "Mínimo 8 caracteres", text: $password, isSecure: true)
            }
            VitrinaButton(title: "Entrar")
            VitrinaButton(title: "Crear cuenta", style: .secondary)
            Spacer()
        }
        .padding(24)
    }
}

// #Vitrina(category: .login, tags: ["pantalla", "textfield"], layout: .device)
#Preview("Login") {
    VitrinaLoginScreen()
}
