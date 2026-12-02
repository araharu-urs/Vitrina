import SwiftCompilerPlugin
import SwiftSyntaxMacros

@main
struct VitrinaMacrosPlugin: CompilerPlugin {
    let providingMacros: [Macro.Type] = [VitrinaMacro.self]
}
