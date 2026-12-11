import Foundation

/// Errors that can stop a capture.
public enum VitrinaRecorderError: LocalizedError {
    case missingWindowScene

    public var errorDescription: String? {
        switch self {
        case .missingWindowScene:
            "There is no active UIWindowScene. The test target needs the app as its Host Application."
        }
    }
}
