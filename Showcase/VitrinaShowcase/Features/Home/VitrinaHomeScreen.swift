import SwiftUI
import Vitrina

struct VitrinaHomeScreen: View {
    var body: some View {
        NavigationView {
            ScrollView {
                VStack(spacing: 16) {
                    VitrinaBanner(message: "Catalog updated")
                    VitrinaCard(title: "Buttons", systemImage: "hand.tap.fill") {
                        Text("Primary and secondary, in the brand color.")
                    }
                    VitrinaCard(title: "Inputs", systemImage: "character.cursor.ibeam") {
                        Text("Text and password fields.")
                    }
                    VitrinaCard(title: "Screens", systemImage: "iphone") {
                        Text("Login, home and settings.")
                    }
                    NavigationLink("Settings") {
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

#Preview("Home") {
    VitrinaHomeScreen()
        .vitrina(category: .screen, tags: ["navigation", "scrollview"], layout: .device)
}
