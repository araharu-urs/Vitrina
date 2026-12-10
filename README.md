# Vitrina

Catálogo web de tus componentes SwiftUI, generado desde tus `#Preview`, en Light y Dark.

**Requisitos:** iOS 15+ (iPhone y iPad), Xcode 16+, Python 3 (el de macOS). Sin dependencias externas ni archivos de configuración.

## Cómo se ve

Un solo comando busca los previews, los captura en el simulador y abre el catálogo:

![Vitrina en la terminal](Docs/Evidencia/01-terminal.png)

Cada componente aparece en Light y Dark, agrupado por categoría, con su archivo y línea:

![Catálogo de Vitrina](Docs/Evidencia/02-catalogo.png)

Las pantallas completas se capturan con `layout: .device`:

![Pantallas en el catálogo con tema oscuro](Docs/Evidencia/03-pantallas-dark.png)

Más capturas (filtros, búsqueda y vista en celular) en [Docs/Evidencia](Docs/Evidencia/README.md).

## Instalación

1. En Xcode, *File → Add Package Dependencies…* y pega:
   ```
   https://github.com/araharu-urs/Vitrina.git
   ```
2. Agrega `Vitrina` a tu app y `VitrinaRecorder` a tu target de Unit Tests. Ese target debe tener tu app como *Host Application*.
3. Agrega `.vitrina/` a tu `.gitignore`.

## Uso

**1. Agrega `.vitrina(category:)` al final de un preview:**

```swift
import Vitrina

#Preview("Primario") {
    PrimaryButton(title: "Continuar")
        .vitrina(category: .button)
}
```

Eso es todo. No cambia cómo se ve el preview; solo le dice a Vitrina que lo incluya.

**2. Genera el catálogo** desde la carpeta de tu `.xcodeproj`:

```bash
python3 <ruta-a-Vitrina>/Tools/vitrina.py run
```

Se abre `http://127.0.0.1:8787` con tus componentes agrupados por categoría. Detén el servidor con `Ctrl+C`.

Si instalaste el paquete por URL, Xcode lo descargó en DerivedData:

```bash
python3 ~/Library/Developer/Xcode/DerivedData/<TuApp>-*/SourcePackages/checkouts/Vitrina/Tools/vitrina.py run
```

## Opciones

Todas son opcionales salvo `category`.

```swift
.vitrina(category: .screen, tags: ["onboarding"], appearances: [.dark], layout: .device)
```

| Argumento | Para qué | Valores |
| -- | -- | -- |
| `category` | Grupo en el catálogo | `.button`, `.text`, `.input`, `.container`, `.list`, `.navigation`, `.feedback`, `.media`, `.login`, `.screen`, `.other` o un texto: `"Tarjetas"` |
| `tags` | Palabras para buscarlo | `["cta", "primario"]` |
| `appearances` | En qué modos se captura | `[.light]`, `[.dark]` (por defecto, ambos) |
| `layout` | Tamaño de la captura | `.sizeThatFits` (por defecto), `.device` (pantalla completa), `.fixed(width: 320, height: 200)` |

Si prefieres no tocar el código del preview, pon las mismas opciones en un comentario justo arriba:

```swift
// #Vitrina(category: .button)
#Preview("Primario") {
    PrimaryButton(title: "Continuar")
}
```

## Comandos

`run` hace todo. Los pasos sueltos sirven para depurar o para CI.

| Comando | Qué hace |
| -- | -- |
| `scan` | Busca los previews y genera `VitrinaGenerated.swift` en el target de tests. |
| `record` | Los captura en el simulador. |
| `build` | Arma el sitio en `.vitrina/site`. |
| `serve` | Sirve el sitio. |
| `run` | Todo lo anterior. |

Usa `--path <carpeta>` para correrlo desde otra carpeta. En Xcode, clic derecho en el proyecto → **Vitrina** ejecuta `scan`.

Vitrina lee tu `.xcodeproj` en cada corrida (app, target de tests y scheme), captura en el iPhone más reciente que tengas instalado y guarda todo en `.vitrina/`.

## Problemas comunes

| Síntoma | Solución |
| -- | -- |
| `La captura no generó el manifiesto` | `VitrinaGenerated.swift` no está en el target de tests. Selecciónalo en Xcode y marca tu target de tests en *Target Membership*. |
| `'X' is inaccessible due to 'private' protection level` | El preview usa un tipo `private`; cámbialo a `internal`. |
| Aviso de `@Previewable` | Aún no se soporta; usa `.constant(...)`. |
| `Unable to find a device matching…` | Instala un simulador de iPhone en Xcode (*Settings → Components*). |
| `No encontré un proyecto .xcodeproj` | Corre Vitrina en la carpeta del proyecto o usa `--path`. |
| `No hay una UIWindowScene activa` | Asigna tu app como *Host Application* del target de tests. |
| `Missing package product 'Vitrina'` | El paquete está abierto en otra ventana de Xcode. Ciérrala y usa *File → Packages → Reset Package Caches*. |

## Licencia

MIT
