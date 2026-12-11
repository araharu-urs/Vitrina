enum VitrinaPluginError: Error, CustomStringConvertible {
    case commandFailed(String, Int32)

    private static let unsandboxedCommands = ["record", "serve", "run"]

    var description: String {
        switch self {
        case let .commandFailed(command, status):
            let message = "vitrina.py \(command) exited with code \(status)"
            guard Self.unsandboxedCommands.contains(where: command.contains) else { return message }
            return message + ". \(command) needs to run outside the sandbox: use `swift package --disable-sandbox vitrina \(command)` or `python3 Tools/vitrina.py \(command)`."
        }
    }
}
