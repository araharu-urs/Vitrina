enum VitrinaPluginError: Error, CustomStringConvertible {
    case commandFailed(String, Int32)

    private static let unsandboxedCommands = ["record", "serve", "run"]

    var description: String {
        switch self {
        case let .commandFailed(command, status):
            let message = "vitrina.py \(command) terminó con código \(status)"
            guard Self.unsandboxedCommands.contains(where: command.contains) else { return message }
            return message + ". \(command) necesita salir del sandbox: usa `swift package --disable-sandbox vitrina \(command)` o `python3 Tools/vitrina.py \(command)`."
        }
    }
}
