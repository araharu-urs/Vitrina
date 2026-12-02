import Foundation

struct VitrinaManifest: Encodable {
    let version = 1
    let generatedAt: Date
    let device: String
    let entries: [Entry]

    struct Entry: Encodable {
        let id: String
        let name: String
        let category: String
        let tags: [String]
        let file: String
        let line: Int
        let layout: String
        let snapshots: [Snapshot]
    }

    struct Snapshot: Encodable {
        let appearance: String
        let image: String
        let width: Double
        let height: Double
    }
}
