import SwiftUI
import Vitrina

struct VitrinaLoginScreen: View {
    @State private var email = ""
    @State private var password = ""

    var body: some View {
        VStack(spacing: 24) {
            VitrinaHeading(title: "Welcome", subtitle: "Sign in to see the catalog.")
            VStack(spacing: 16) {
                VitrinaInputField(label: "Email", placeholder: "name@email.com", text: $email)
                VitrinaInputField(label: "Password", placeholder: "At least 8 characters", text: $password, isSecure: true)
            }
            VitrinaButton(title: "Sign in")
            VitrinaButton(title: "Create account", style: .secondary)
            Spacer()
        }
        .padding(24)
    }
}

// #Vitrina(category: .login, tags: ["screen", "textfield"], layout: .device)
#Preview("Login") {
    VitrinaLoginScreen()
}
