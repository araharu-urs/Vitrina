# Vitrina

Catálogo web de tus componentes SwiftUI, generado desde tus `#Preview`, en Light y Dark.

**Requisitos:** iOS 15+ (iPhone y iPad), Xcode 16+, Python 3 (el de macOS). Sin dependencias externas.

## Instalación

1. **Agrega el paquete** en Xcode (*File → Add Package Dependencies…*):
   ```
   https://github.com/araharu-urs/Vitrina.git
   ```
2. **Enlaza los productos:** `Vitrina` a tu app y `VitrinaRecorder` a tu target de Unit Tests. El target de tests debe tener tu app como *Host Application*.
3. **Crea `vitrina.json`** junto a tu `.xcodeproj`:
   ```json
   {
     "module": "MiApp",
     "sources": ["MiApp"],
     "generated": "MiAppTests/VitrinaGenerated.swift",
     "project": "MiApp.xcodeproj",
     "scheme": "MiApp",
     "testTarget": "MiAppTests",
     "destination": "platform=iOS Simulator,name=iPhone 17 Pro",
     "output": ".vitrina"
   }
   ```
   Agrega `.vitrina/` a tu `.gitignore`.

## Marcar previews

Elige cualquiera de las dos formas:

```swift
#Preview("Primario") {
    PrimaryButton(title: "Continuar")
        .vitrina(category: .button, tags: ["cta"])
}
```

```swift
// #Vitrina(category: .button, tags: ["cta"])
#Preview("Primario") {
    PrimaryButton(title: "Continuar")
}
```

| Argumento | Valores | Por defecto |
| -- | -- | -- |
| `category` | `.button`, `.text`, `.input`, `.container`, `.list`, `.navigation`, `.feedback`, `.media`, `.login`, `.screen`, `.other` o un texto propio | obligatorio |
| `tags` | `["cta"]` | `[]` |
| `appearances` | `[.light]`, `[.dark]` | ambas |
| `layout` | `.sizeThatFits`, `.device` (pantalla completa), `.fixed(width:height:)` | `.sizeThatFits` |

## Generar el catálogo

```bash
python3 <ruta-a-Vitrina>/Tools/vitrina.py run
```

Busca los previews, los captura en el simulador y abre el catálogo en `http://127.0.0.1:8787`. Si instalaste por URL, el script está en `~/Library/Developer/Xcode/DerivedData/<TuApp>-*/SourcePackages/checkouts/Vitrina/Tools/vitrina.py`.

| Comando | Qué hace |
| -- | -- |
| `scan` | Genera `VitrinaGenerated.swift` en el target de tests. |
| `record` | Captura en el simulador. |
| `build` | Arma el sitio en `.vitrina/site`. |
| `serve` | Sirve el sitio. |
| `run` | Todo lo anterior. |

También puedes correr `scan` con clic derecho en el proyecto → **Vitrina**.

## Problemas comunes

| Síntoma | Solución |
| -- | -- |
| `'X' is inaccessible due to 'private' protection level` | El preview usa un tipo `private`; cámbialo a `internal`. |
| Aviso de `@Previewable` | Aún no se soporta; usa `.constant(...)`. |
| `Unable to find a device matching…` | Cambia `destination` por un simulador de `xcrun simctl list devices available`. |
| `No hay una UIWindowScene activa` | Asigna tu app como *Host Application* del target de tests. |
| `Missing package product 'Vitrina'` | El paquete está abierto en otra ventana de Xcode. Ciérrala y usa *File → Packages → Reset Package Caches*. |

## Licencia

MIT
