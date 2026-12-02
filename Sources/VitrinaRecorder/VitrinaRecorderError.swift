import Foundation

/// Errores que pueden detener una captura.
public enum VitrinaRecorderError: LocalizedError {
    case missingWindowScene

    public var errorDescription: String? {
        switch self {
        case .missingWindowScene:
            "No hay una UIWindowScene activa. El target de tests necesita la app como Host Application."
        }
    }
}
