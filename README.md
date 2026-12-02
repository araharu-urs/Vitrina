# Vitrina

Catálogo web de componentes SwiftUI generado directamente desde tus `#Preview`.

Marcas los previews que quieres publicar, Vitrina los captura en el simulador en **Light y Dark** y arma un sitio local agrupado por categoría, con búsqueda y enlace directo a cada componente. Es el equivalente iOS de [Arkive](https://github.com/infinum/arkive) para Android.

```swift
#Preview("Primario") {
    PrimaryButton(title: "Continuar")
        .vitrina(category: .button, tags: ["cta"])
}
```

```bash
python3 Tools/vitrina.py run   # scan → captura en simulador → sitio en http://127.0.0.1:8787
```

## Requisitos

- iOS 15 o superior (iPhone y iPad).
- Xcode 16 o superior.
- Python 3.9 o superior (el que trae macOS sirve).
- Sin dependencias externas: solo SwiftUI, UIKit, Foundation y la librería estándar de Python.

## Instalación

### 1. Agregar el paquete

En Xcode: **File → Add Package Dependencies…** y pega:

```
https://github.com/araharu-urs/Vitrina.git
```

Elige la regla **Up to Next Major Version** desde `0.1.0`.

### 2. Enlazar los productos

| Producto | Target |
| -- | -- |
| `Vitrina` | Tu app |
| `VitrinaRecorder` | Tu target de **Unit Tests** |

El target de tests debe tener tu app como **Host Application** (es el valor por defecto en proyectos nuevos). Vitrina necesita una escena de la app para dibujar.

### 3. Crear `vitrina.json`

En la carpeta donde está tu `.xcodeproj`:

```json
{
  "module": "MiApp",
  "sources": ["MiApp"],
  "generated": "MiAppTests/VitrinaGenerated.swift",
  "project": "MiApp.xcodeproj",
  "scheme": "MiApp",
  "testTarget": "MiAppTests",
  "destination": "platform=iOS Simulator,name=iPhone 17 Pro",
  "output": ".vitrina",
  "port": 8787
}
```

| Clave | Qué es |
| -- | -- |
| `module` | Nombre del módulo de tu app (el que usas en `@testable import`). Si el target tiene guiones, el módulo usa guion bajo: `mi-app` → `mi_app`. |
| `sources` | Carpetas donde buscar previews. |
| `generated` | Dónde escribir el archivo generado. Debe quedar dentro del target de tests. |
| `project` o `workspace` | Tu proyecto o workspace. |
| `scheme` | Scheme que corre los tests. |
| `testTarget` | Nombre del target de tests. |
| `destination` | Simulador fijo para que las capturas sean consistentes. Usa un iPad para capturar en tableta. |
| `output` | Carpeta de salida (agrégala a tu `.gitignore`). |

`python3 Tools/vitrina.py init` crea este archivo con valores de ejemplo.

### 4. Marcar previews

Hay dos formas equivalentes. Usa la que prefieras.

**Modificador** dentro del preview:

```swift
#Preview("Primario") {
    PrimaryButton(title: "Continuar")
        .vitrina(category: .button, tags: ["cta"])
}
```

**Comentario marcador** en la línea de arriba del `#Preview`:

```swift
// #Vitrina(category: .button, tags: ["cta"])
#Preview("Primario") {
    PrimaryButton(title: "Continuar")
}
```

El comentario debe ir inmediatamente antes del `#Preview` (solo puede haber otros comentarios o líneas vacías en medio) y en una sola línea. En ambos casos los argumentos se validan con el compilador, porque se copian al código generado.

### 5. Generar el catálogo

```bash
python3 <ruta-a-Vitrina>/Tools/vitrina.py run
```

La primera vez, `scan` crea `VitrinaGenerated.swift`. Con carpetas sincronizadas (proyectos de Xcode 16+) entra solo al target; con grupos clásicos, agrégalo una vez al target de tests.

## Opciones de marcado

| Argumento | Valores | Por defecto |
| -- | -- | -- |
| `category` | `.button`, `.text`, `.input`, `.container`, `.list`, `.navigation`, `.feedback`, `.media`, `.login`, `.screen`, `.other`, o cualquier texto: `"Tarjetas"` | obligatorio |
| `tags` | `["cta", "primario"]` | `[]` |
| `appearances` | `[.light]`, `[.dark]`, `[.light, .dark]` | ambas |
| `layout` | `.sizeThatFits`, `.device`, `.fixed(width:height:)` | `.sizeThatFits` |

- `.sizeThatFits`: el tamaño que pide el componente, con el ancho del dispositivo como límite.
- `.device`: pantalla completa del simulador. Para pantallas y flujos.
- `.fixed`: tamaño exacto en puntos.

## Comandos

| Comando | Qué hace |
| -- | -- |
| `init` | Crea `vitrina.json` con valores de ejemplo. |
| `scan` | Busca los previews marcados y escribe `VitrinaGenerated.swift` con las entradas y el test `VitrinaCapture`. |
| `record` | Corre `VitrinaCapture` en el simulador y guarda las imágenes y `vitrina-manifest.json` en `<output>/capture`. |
| `build` | Arma el sitio estático en `<output>/site`. |
| `serve` | Sirve el sitio en `http://127.0.0.1:<port>`. `--no-open` para no abrir el navegador. |
| `run` | `scan` + `record` + `build` + `serve`. |

Todos aceptan `--config <ruta>` si `vitrina.json` no está en la carpeta actual.

`record` usa su propia carpeta de DerivedData dentro de `<output>`, así que puedes tener Xcode abierto mientras corre.

## Plugin de SPM y de Xcode

El paquete incluye el command plugin `vitrina`, para no tener que buscar dónde quedó `vitrina.py`.

**Desde Xcode:** clic derecho en el proyecto → **Vitrina**. Sin argumentos corre `scan`.

**Desde la terminal** (en paquetes SPM):

```bash
swift package --allow-writing-to-package-directory vitrina scan
swift package --disable-sandbox vitrina run
```

El plugin corre en el sandbox de SwiftPM. Dentro del sandbox funcionan `init`, `scan` y `build`. `record`, `serve` y `run` necesitan `xcodebuild` y la red local, así que requieren `--disable-sandbox` o el CLI directo. Desde Xcode, usa el plugin para `scan` y el CLI para capturar.

Cuando instalas Vitrina por URL, el CLI está en:

```bash
~/Library/Developer/Xcode/DerivedData/<TuApp>-*/SourcePackages/checkouts/Vitrina/Tools/vitrina.py
```

## Catálogo web

- Categorías con contador y búsqueda por nombre, tag o archivo.
- Filtro **Ambas / Light / Dark**.
- Clic en una captura para verla en grande.
- Clic en `archivo:línea` para copiarlo.
- Enlace directo a cada componente: `http://127.0.0.1:8787/#<id>`.

## Integración continua

`.github/workflows/vitrina.yml` compila el paquete y genera el catálogo de la app `Showcase/` en un runner de macOS. El sitio queda como artifact `vitrina-catalogo`.

Para tu app, el mismo flujo:

```yaml
- run: python3 path/to/Vitrina/Tools/vitrina.py scan
- run: python3 path/to/Vitrina/Tools/vitrina.py record
- run: python3 path/to/Vitrina/Tools/vitrina.py build
- uses: actions/upload-artifact@v4
  with:
    name: vitrina-catalogo
    path: .vitrina/site
```

## Arquitectura

```
Vitrina/
├── Sources/
│   ├── Vitrina/            API pública que importa la app
│   └── VitrinaRecorder/    Render y captura en el simulador
├── Plugins/
│   └── VitrinaPlugin/      Command plugin `vitrina` (SPM y Xcode)
├── Tools/
│   ├── vitrina.py          Punto de entrada del CLI
│   └── vitrina_cli/        scan, generador, xcodebuild, sitio y servidor
└── Showcase/               App de ejemplo (iOS 15+) usada por el CI
```

**Flujo:**

1. `scan` lee el código fuente. Ignora comentarios y strings, encuentra cada `#Preview` marcado y copia su cuerpo a `VitrinaGenerated.swift`, dentro del target de tests (por eso se usa `@testable import`).
2. `record` ejecuta el test generado con `xcodebuild`. `VitrinaRecorder` monta cada vista en un `UIHostingController` dentro de una `UIWindow`, fuerza Light o Dark con `overrideUserInterfaceStyle` y la dibuja con `drawHierarchy`, lo que también captura `TextField`, `List` y `ScrollView`.
3. `build` copia la web y las capturas a un sitio estático y `serve` lo sirve.

iOS no tiene un renderer fuera del simulador (como Paparazzi en Android). Por eso la captura corre como un test.

## Problemas comunes

| Síntoma | Causa y solución |
| -- | -- |
| El test generado no compila: `'X' is inaccessible due to 'private' protection level` | El preview usa un tipo `private` del archivo. El código se copia a otro archivo, así que el tipo debe ser `internal` (o declararse dentro del cuerpo del preview). |
| `aviso: ... usa @Previewable, aún no soportado` | Los previews con `@Previewable` se omiten por ahora. Usa `.constant(...)` o una vista contenedora con `@State`. |
| `Unable to find a device matching the provided destination specifier` | El simulador de `destination` no existe. Lista los disponibles con `xcrun simctl list devices available`. |
| `No hay una UIWindowScene activa` | El target de tests no tiene **Host Application**. Asígnale tu app en *General → Testing*. |
| `VitrinaCapture` no se ejecuta | `VitrinaGenerated.swift` no pertenece al target de tests, o `testTarget` en `vitrina.json` no coincide con el nombre del target. |
| Xcode marca `Missing package product 'Vitrina'` | Ocurre si el proyecto se modificó con Xcode abierto. Usa **File → Packages → Reset Package Caches** o cierra y abre el proyecto. |

## Licencia

MIT. Consulta [LICENSE](LICENSE).
