import Foundation
import Vitrina

struct VitrinaStore {
    static let manifestName = "vitrina-manifest.json"

    let directory: URL

    private var imagesDirectory: URL {
        directory.appendingPathComponent("images", isDirectory: true)
    }

    func prepare() throws {
        let fileManager = FileManager.default
        if fileManager.fileExists(atPath: directory.path) {
            try fileManager.removeItem(at: directory)
        }
        try fileManager.createDirectory(at: imagesDirectory, withIntermediateDirectories: true)
    }

    func write(_ snapshot: VitrinaSnapshot, for entry: VitrinaEntry) throws -> String {
        let name = "\(entry.id)-\(snapshot.appearance.rawValue).png"
        try snapshot.png.write(to: imagesDirectory.appendingPathComponent(name), options: .atomic)
        return "images/\(name)"
    }

    func write(_ manifest: VitrinaManifest) throws -> URL {
        let encoder = JSONEncoder()
        encoder.outputFormatting = [.prettyPrinted, .sortedKeys, .withoutEscapingSlashes]
        encoder.dateEncodingStrategy = .iso8601
        let url = directory.appendingPathComponent(Self.manifestName)
        try encoder.encode(manifest).write(to: url, options: .atomic)
        return url
    }
}
