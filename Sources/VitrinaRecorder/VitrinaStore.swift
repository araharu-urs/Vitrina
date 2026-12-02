import Foundation
import Vitrina

struct VitrinaStore {
    static let manifestName = "vitrina-manifest.json"

    let directory: URL

    private var imagesDirectory: URL {
        directory.appending(path: "images", directoryHint: .isDirectory)
    }

    func prepare() throws {
        let fileManager = FileManager.default
        if fileManager.fileExists(atPath: directory.path(percentEncoded: false)) {
            try fileManager.removeItem(at: directory)
        }
        try fileManager.createDirectory(at: imagesDirectory, withIntermediateDirectories: true)
    }

    func write(_ snapshot: VitrinaSnapshot, for entry: VitrinaEntry) throws -> String {
        let name = "\(entry.id)-\(snapshot.appearance.rawValue).png"
        try snapshot.png.write(to: imagesDirectory.appending(path: name), options: .atomic)
        return "images/\(name)"
    }

    func write(_ manifest: VitrinaManifest) throws -> URL {
        let encoder = JSONEncoder()
        encoder.outputFormatting = [.prettyPrinted, .sortedKeys, .withoutEscapingSlashes]
        encoder.dateEncodingStrategy = .iso8601
        let url = directory.appending(path: Self.manifestName)
        try encoder.encode(manifest).write(to: url, options: .atomic)
        return url
    }
}
