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

// #Vitrina(category: .text, tags: ["title"])
#Preview("Heading") {
    VitrinaHeading(title: "Vitrina", subtitle: "Every component in one place.")
        .padding()
}
