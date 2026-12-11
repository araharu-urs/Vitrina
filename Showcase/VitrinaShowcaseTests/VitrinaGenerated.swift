// Generado por vitrina.py scan. No editar a mano.

import Foundation
import SwiftUI
import Testing
import Vitrina
import VitrinaRecorder
@testable import VitrinaShowcase

enum VitrinaGenerated {
    static let outputDirectory = URL(fileURLWithPath: #filePath)
        .deletingLastPathComponent()
        .appendingPathComponent("../.vitrina/capture")
        .standardizedFileURL

    @MainActor
    static let entries: [VitrinaEntry] = [
        VitrinaEntry(
            id: "vitrinabutton-primario",
            name: "Primario",
            file: "VitrinaShowcase/DesignSystem/Buttons/VitrinaButton.swift",
            line: 38,
            metadata: VitrinaMetadata(category: .button, tags: ["cta", "primario"])
        ) {
            VitrinaButton(title: "Continuar")
                .padding()
                .vitrina(category: .button, tags: ["cta", "primario"])
        },
        VitrinaEntry(
            id: "vitrinabutton-secundario",
            name: "Secundario",
            file: "VitrinaShowcase/DesignSystem/Buttons/VitrinaButton.swift",
            line: 45,
            metadata: VitrinaMetadata(category: .button, tags: ["secundario"])
        ) {
            VitrinaButton(title: "Ahora no", style: .secondary)
                .padding()
        },
        VitrinaEntry(
            id: "vitrinacard-tarjeta",
            name: "Tarjeta",
            file: "VitrinaShowcase/DesignSystem/Containers/VitrinaCard.swift",
            line: 24,
            metadata: VitrinaMetadata(category: .container, tags: ["card"])
        ) {
            VitrinaCard(title: "Plan Pro", systemImage: "star.fill") {
                Text("Incluye todos los componentes y capturas en Light y Dark.")
            }
            .padding()
            .vitrina(category: .container, tags: ["card"])
        },
        VitrinaEntry(
            id: "vitrinabadge-insignias",
            name: "Insignias",
            file: "VitrinaShowcase/DesignSystem/Feedback/VitrinaBadge.swift",
            line: 16,
            metadata: VitrinaMetadata(category: .unclassified)
        ) {
            HStack {
                VitrinaBadge(text: "Nuevo")
                VitrinaBadge(text: "Pro")
            }
            .padding()
        },
        VitrinaEntry(
            id: "vitrinabanner-banner-nocturno",
            name: "Banner nocturno",
            file: "VitrinaShowcase/DesignSystem/Feedback/VitrinaBanner.swift",
            line: 22,
            metadata: VitrinaMetadata(category: .feedback, tags: ["solo-dark"], appearances: [.dark])
        ) {
            VitrinaBanner(message: "Catálogo actualizado")
                .padding()
                .vitrina(category: .feedback, tags: ["solo-dark"], appearances: [.dark])
        },
        VitrinaEntry(
            id: "vitrinainputfield-campo-de-texto",
            name: "Campo de texto",
            file: "VitrinaShowcase/DesignSystem/Inputs/VitrinaInputField.swift",
            line: 31,
            metadata: VitrinaMetadata(category: .input, tags: ["textfield"])
        ) {
            VitrinaInputField(label: "Correo", placeholder: "nombre@correo.com", text: .constant("ana@vitrina.mx"))
                .padding()
                .vitrina(category: .input, tags: ["textfield"])
        },
        VitrinaEntry(
            id: "vitrinainputfield-campo-vacio",
            name: "Campo vacío",
            file: "VitrinaShowcase/DesignSystem/Inputs/VitrinaInputField.swift",
            line: 38,
            metadata: VitrinaMetadata(category: .input, tags: ["securefield", "placeholder"])
        ) {
            VitrinaInputField(label: "Contraseña", placeholder: "Mínimo 8 caracteres", text: .constant(""), isSecure: true)
                .padding()
        },
        VitrinaEntry(
            id: "vitrinaheading-encabezado",
            name: "Encabezado",
            file: "VitrinaShowcase/DesignSystem/Text/VitrinaHeading.swift",
            line: 22,
            metadata: VitrinaMetadata(category: .text, tags: ["titulo"])
        ) {
            VitrinaHeading(title: "Vitrina", subtitle: "Todos los componentes en un solo lugar.")
                .padding()
        },
        VitrinaEntry(
            id: "vitrinahomescreen-inicio",
            name: "Inicio",
            file: "VitrinaShowcase/Features/Home/VitrinaHomeScreen.swift",
            line: 32,
            metadata: VitrinaMetadata(category: .screen, tags: ["navigation", "scrollview"], layout: .device)
        ) {
            VitrinaHomeScreen()
                .vitrina(category: .screen, tags: ["navigation", "scrollview"], layout: .device)
        },
        VitrinaEntry(
            id: "vitrinaloginscreen-login",
            name: "Login",
            file: "VitrinaShowcase/Features/Login/VitrinaLoginScreen.swift",
            line: 24,
            metadata: VitrinaMetadata(category: .login, tags: ["pantalla", "textfield"], layout: .device)
        ) {
            VitrinaLoginScreen()
        },
        VitrinaEntry(
            id: "vitrinasettingsscreen-ajustes",
            name: "Ajustes",
            file: "VitrinaShowcase/Features/Settings/VitrinaSettingsScreen.swift",
            line: 31,
            metadata: VitrinaMetadata(category: .list, tags: ["list", "toggle"], layout: .fixed(width: 402, height: 520))
        ) {
            NavigationView {
                VitrinaSettingsScreen()
            }
            .navigationViewStyle(.stack)
            .vitrina(category: .list, tags: ["list", "toggle"], layout: .fixed(width: 402, height: 520))
        },
    ]
}

@Suite("Vitrina")
struct VitrinaCapture {
    @Test @MainActor
    func record() throws {
        try VitrinaRecorder(outputDirectory: VitrinaGenerated.outputDirectory).record(VitrinaGenerated.entries)
    }
}
