import SwiftUI
import Vitrina

struct VitrinaSettingsScreen: View {
    @State private var notifications = true
    @State private var darkCatalog = false

    var body: some View {
        List {
            Section("Preferencias") {
                Toggle("Notificaciones", isOn: $notifications)
                Toggle("Catálogo en Dark", isOn: $darkCatalog)
            }
            Section("Cuenta") {
                row("Plan", value: "Pro")
                row("Versión", value: "0.1.0")
            }
        }
        .navigationTitle("Ajustes")
    }

    private func row(_ title: String, value: String) -> some View {
        HStack {
            Text(title)
            Spacer()
            Text(value).foregroundColor(.secondary)
        }
    }
}

#Preview("Ajustes") {
    NavigationView {
        VitrinaSettingsScreen()
    }
    .navigationViewStyle(.stack)
    .vitrina(category: .list, tags: ["list", "toggle"], layout: .fixed(width: 402, height: 520))
}
