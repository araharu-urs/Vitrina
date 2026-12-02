import UIKit
import Vitrina

extension VitrinaAppearance {
    var userInterfaceStyle: UIUserInterfaceStyle {
        switch self {
        case .light: .light
        case .dark: .dark
        }
    }
}
