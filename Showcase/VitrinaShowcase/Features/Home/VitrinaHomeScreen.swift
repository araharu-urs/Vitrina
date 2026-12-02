import SwiftUI
import Vitrina

struct VitrinaHomeScreen: View {
    var body: some View {
        NavigationView {
            ScrollView {
                VStack(spacing: 16) {
                    VitrinaBanner(message: "Catálogo actualizado")
                    VitrinaCard(title: "Botones", systemImage: "hand.tap.fill") {
                        Text("Primario y secundario, con el color de marca.")
                    }
                    VitrinaCard(title: "Entradas", systemImage: "character.cursor.ibeam") {
                        Text("Campos de texto y contraseña.")
                    }
                    VitrinaCard(title: "Pantallas", systemImage: "iphone") {
                        Text("Login, inicio y ajustes.")
                    }
                    NavigationLink("Ajustes") {
                        VitrinaSettingsScreen()
                    }
                    .padding(.top, 8)
                }
                .padding()
            }
            .navigationTitle("Vitrina")
        }
        .navigationViewStyle(.stack)
    }
}

#Preview("Inicio") {
    VitrinaHomeScreen()
        .vitrina(category: .screen, tags: ["navigation", "scrollview"], layout: .device)
}
