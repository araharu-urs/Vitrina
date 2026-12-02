import SwiftUI
import Vitrina

struct VitrinaHeading: View {
    let title: String
    var subtitle: String?

    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(title)
                .font(.largeTitle.bold())
            if let subtitle {
                Text(subtitle)
                    .foregroundColor(.secondary)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

// #Vitrina(category: .text, tags: ["titulo"])
#Preview("Encabezado") {
    VitrinaHeading(title: "Vitrina", subtitle: "Todos los componentes en un solo lugar.")
        .padding()
}
