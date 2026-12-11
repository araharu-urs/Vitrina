import Foundation
import UIKit
import Vitrina

/// Captures the catalog entries in the simulator and writes the images along with `vitrina-manifest.json`.
///
/// Runs from the test that `vitrina.py scan` generates in the app's test target.
@MainActor
public struct VitrinaRecorder {
    private let store: VitrinaStore
    private let renderer = VitrinaRenderer()

    public init(outputDirectory: URL) {
        self.store = VitrinaStore(directory: outputDirectory)
    }

    @discardableResult
    public func record(_ entries: [VitrinaEntry]) throws -> URL {
        try store.prepare()
        let manifestEntries = try entries.map(record)
        let manifest = VitrinaManifest(
            generatedAt: Date(),
            device: "\(UIDevice.current.name) · iOS \(UIDevice.current.systemVersion)",
            entries: manifestEntries
        )
        return try store.write(manifest)
    }

    private func record(_ entry: VitrinaEntry) throws -> VitrinaManifest.Entry {
        let snapshots = try entry.metadata.appearances.map { appearance in
            let snapshot = try renderer.render(entry, in: appearance)
            let image = try store.write(snapshot, for: entry)
            return VitrinaManifest.Snapshot(
                appearance: appearance.rawValue,
                image: image,
                width: snapshot.size.width,
                height: snapshot.size.height
            )
        }
        return VitrinaManifest.Entry(
            id: entry.id,
            name: entry.name,
            category: entry.metadata.category.rawValue,
            tags: entry.metadata.tags,
            file: entry.file,
            line: entry.line,
            layout: entry.metadata.layout.manifestValue,
            snapshots: snapshots
        )
    }
}
