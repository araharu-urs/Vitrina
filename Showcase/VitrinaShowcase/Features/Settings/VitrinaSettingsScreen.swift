import SwiftUI
import Vitrina

struct VitrinaSettingsScreen: View {
    @State private var notifications = true
    @State private var darkCatalog = false

    var body: some View {
        List {
            Section("Preferences") {
                Toggle("Notifications", isOn: $notifications)
                Toggle("Dark catalog", isOn: $darkCatalog)
            }
            Section("Account") {
                row("Plan", value: "Pro")
                row("Version", value: "0.1.0")
            }
        }
        .navigationTitle("Settings")
    }

    private func row(_ title: String, value: String) -> some View {
        HStack {
            Text(title)
            Spacer()
            Text(value).foregroundColor(.secondary)
        }
    }
}

#Preview("Settings") {
    NavigationView {
        VitrinaSettingsScreen()
    }
    .navigationViewStyle(.stack)
    .vitrina(category: .list, tags: ["list", "toggle"], layout: .fixed(width: 402, height: 520))
}
