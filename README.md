# Vitrina

![Vitrina: web catalog of SwiftUI components](Docs/vitrina-flyer.jpg)

A web catalog of your SwiftUI components, generated from your `#Preview`s, in Light and Dark.

**Requirements:** iOS 15+ (iPhone and iPad), Xcode 16+, Python 3 (the one that ships with macOS). No external dependencies and no configuration files.

## What it looks like

A single command finds your previews, captures them in the simulator and opens the catalog:

![Vitrina in the terminal](Docs/Screenshots/01-terminal.png)

Every component appears in Light and Dark, grouped by category, with its file and line:

![Vitrina catalog](Docs/Screenshots/02-catalog.png)

Click a component to open it on a canvas, with Day and Night side by side:

![Canvas with a screen in Day and Night](Docs/Screenshots/10-canvas.png)

Previews without `.vitrina(...)` show up under **Unclassified**, and the toggle at the top shows or hides them:

![Unclassified section with its toggle](Docs/Screenshots/12-unclassified.png)

More screenshots (filters, search, mobile and tablet) in [Docs/Screenshots](Docs/Screenshots/README.md).

## First time in a project

| Step | What to do | Where |
| -- | -- | -- |
| 1 | Add the package `https://github.com/araharu-urs/Vitrina.git`. Link `Vitrina` to your app and `VitrinaRecorder` to your tests. | Xcode → *File → Add Package Dependencies…* |
| 2 | Add `.vitrina(category:)` at the end of every `#Preview` you want in the catalog. The category is the group it appears in: pick one from the list (`.button`, `.text`, `.input`, `.container`, `.list`, `.navigation`, `.feedback`, `.media`, `.login`, `.screen`, `.other`) or write your own in quotes, for example `"Cards"`. | Your code |
| 3 | Right-click the blue project icon → **Vitrina**. It creates the `vitrina` file; commit it. | Xcode, left panel (`⌘1`) |

Add `.vitrina/` to your `.gitignore`. That is where Vitrina stores the captures and the build, which should not be committed.

`#Preview`s without `.vitrina(...)` also appear, in the **Unclassified** section at the end of the catalog. If a preview uses something `private` from its file, Vitrina cannot copy it: it skips it and warns you in the terminal.

```swift
#Preview("Primary") {
    PrimaryButton(title: "Continue")
        .vitrina(category: .button)        // from the list
}

#Preview("Pro plan") {
    PlanCard(plan: .pro)
        .vitrina(category: "Cards")        // your own category
}
```

## Every time you want to see the catalog

| Step | What to do | Where |
| -- | -- | -- |
| 1 | Update to the latest version of the package. | Xcode → *File → Packages → Update to Latest Package Versions* |
| 2 | Build. | Xcode → `⌘B` |
| 3 | Run Vitrina: `./vitrina run` | Terminal, in the project folder |

- The catalog opens in your browser. To close it, press `Ctrl + C` in the terminal.
- If you add new screens, repeat this table.

## The catalog

- On the left, **All** and the categories: pick one to see only those components.
- At the top, the search box (by name, tag or file), the **Both / Light / Dark** filters and the **Unclassified** toggle, which shows or hides previews without `.vitrina(...)`.
- Click a component to open it on the canvas, with its **Day** and **Night** versions side by side. Go back with **← category** or `Esc`.
- Click the file path to copy it and find it in Xcode.

## Options

Everything is optional except `category`.

```swift
.vitrina(category: .screen, tags: ["onboarding"], appearances: [.dark], layout: .device)
```

| Argument | Purpose | Values |
| -- | -- | -- |
| `category` | Group in the catalog | `.button`, `.text`, `.input`, `.container`, `.list`, `.navigation`, `.feedback`, `.media`, `.login`, `.screen`, `.other` or a string: `"Cards"` |
| `tags` | Words to search for it | `["cta", "primary"]` |
| `appearances` | Which modes to capture | `[.light]`, `[.dark]` (both by default) |
| `layout` | Capture size | `.sizeThatFits` (default), `.device` (full screen), `.fixed(width: 320, height: 200)` |

If you prefer not to touch the preview code, put the same options in a comment right above it:

```swift
// #Vitrina(category: .button)
#Preview("Primary") {
    PrimaryButton(title: "Continue")
}
```

## Commands

`./vitrina run` does everything. The individual steps are useful for debugging or CI.

| Command | What it does |
| -- | -- |
| `./vitrina scan` | Finds the previews, generates `VitrinaGenerated.swift` in the test target and updates the `vitrina` script. This is what right-click → **Vitrina** does in Xcode. |
| `./vitrina record` | Captures them in the simulator. |
| `./vitrina build` | Builds the site in `.vitrina/site`. |
| `./vitrina serve` | Serves the site. |
| `./vitrina run` | All of the above. |

Without the script, the same commands run with `python3 <path-to-Vitrina>/Tools/vitrina.py --path <project-folder> run`.

Vitrina reads your `.xcodeproj` on every run (app, test target and scheme) and stores everything in `.vitrina/`.

Captures are taken on a dedicated simulator, *Vitrina iPhone 17 Pro*, with the newest iOS you have installed. Vitrina creates it the first time, boots it without opening the Simulator app and shuts it down when it finishes, so it never touches the simulators you work with. If the Simulator app is already open, it may show its window while capturing.

## Troubleshooting

| Message | Solution |
| -- | -- |
| `could not find this project's Vitrina package` | Open the project in Xcode and build once (`⌘B`) so it downloads the package. |
| `zsh: no such file or directory: ./vitrina` | Step 3 of *First time in a project* is missing: right-click the project → **Vitrina**. |
| `The capture did not produce a manifest` | `VitrinaGenerated.swift` is not in the test target. Select it in Xcode and check your test target under *Target Membership*. |
| `warning: … uses X, which is private to its file …; skipped` | The preview uses something `private` or `fileprivate`. Change it to `internal` to see it in Vitrina. |
| `'X' is inaccessible due to 'private' protection level` | Vitrina did not detect the `private`. Change `X` to `internal`. |
| `@Previewable` warning | Not supported yet; use `.constant(...)`. |
| `Port 8787 is busy` | Another catalog is open. Go to that terminal, press `Ctrl+C` and run `./vitrina run` again. |
| `No iOS simulators` | Install the iOS platform in Xcode (*Settings → Components*). |
| `No .xcodeproj project found` | Run Vitrina in the project folder or use `--path`. |
| `There is no active UIWindowScene` | Set your app as the *Host Application* of the test target. |
| `Missing package product 'Vitrina'` | The package is open in another Xcode window. Close it and use *File → Packages → Reset Package Caches*. |

## License

MIT
