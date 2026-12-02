import Vitrina

extension VitrinaLayout {
    var manifestValue: String {
        switch self {
        case .sizeThatFits: "sizeThatFits"
        case .device: "device"
        case let .fixed(width, height): "fixed(\(Int(width))x\(Int(height)))"
        }
    }
}
