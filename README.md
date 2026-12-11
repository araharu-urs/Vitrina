# Vitrina

Catálogo web de tus componentes SwiftUI, generado desde tus `#Preview`, en Light y Dark.

**Requisitos:** iOS 15+ (iPhone y iPad), Xcode 16+, Python 3 (el de macOS). Sin dependencias externas ni archivos de configuración.

## Cómo se ve

Un solo comando busca los previews, los captura en el simulador y abre el catálogo:

![Vitrina en la terminal](Docs/Evidencia/01-terminal.png)

Cada componente aparece en Light y Dark, agrupado por categoría, con su archivo y línea:

![Catálogo de Vitrina](Docs/Evidencia/02-catalogo.png)

Al dar clic en un componente se abre en un lienzo, con Día y Noche lado a lado:

![Lienzo con una pantalla en Día y Noche](Docs/Evidencia/10-lienzo.png)

Más capturas (filtros, búsqueda y vista en celular) en [Docs/Evidencia](Docs/Evidencia/README.md).

## Instalación (una sola vez)

1. **Agrega el paquete.** En Xcode, *File → Add Package Dependencies…* y pega:
   ```
   https://github.com/araharu-urs/Vitrina.git
   ```
   Agrega `Vitrina` a tu app y `VitrinaRecorder` a tu target de Unit Tests (ese target debe tener tu app como *Host Application*).
2. **Marca tus previews** con `.vitrina(category:)`. No cambia cómo se ven; solo le dice a Vitrina que los incluya:
   ```swift
   import Vitrina

   #Preview("Primario") {
       PrimaryButton(title: "Continuar")
           .vitrina(category: .button)
   }
   ```
3. **Crea el script `vitrina`:** en Xcode, clic derecho en el ícono azul de tu proyecto → **Vitrina**. Súbelo a git para que tu equipo no repita este paso, y agrega `.vitrina/` a tu `.gitignore`.

<details>
<summary>Paso 3 con más detalle</summary>

1. Abre el navegador de archivos, el panel de la izquierda (`⌘1`).
2. Hasta arriba está el ícono azul con el nombre de tu proyecto. Es el proyecto, no una carpeta.
3. Haz clic derecho sobre ese ícono. Al final del menú elige **Vitrina** (según la versión de Xcode puede decir `vitrina` o `VitrinaPlugin`).
4. Si Xcode pregunta en qué target correrlo, marca el de tu app y presiona **Run**.
5. Si aparece *Allow Command to Change Files?*, presiona **Allow Command to Change Files**.
6. En la terminal, desde la carpeta del proyecto, `ls` debe mostrar un archivo `vitrina` junto a tu `.xcodeproj`.

Si no encuentras el menú, créalo desde la terminal (solo esta vez):

```bash
python3 ~/Library/Developer/Xcode/DerivedData/<TuApp>-*/SourcePackages/checkouts/Vitrina/Tools/vitrina.py scan
```

</details>

## Uso: 3 pasos

Cada vez que quieras ver el catálogo, también después de agregar o cambiar pantallas:

1. **Actualiza el paquete.** En Xcode, *File → Packages → Update to Latest Package Versions*.
2. **Compila.** `⌘B`.
3. **Corre Vitrina** en la terminal, desde la carpeta de tu proyecto:
   ```bash
   ./vitrina run
   ```

Vitrina busca tus previews, los captura en Light y Dark en su propio iPhone (*Vitrina iPhone 17 Pro*, en segundo plano) y abre el catálogo en `http://127.0.0.1:8787`. La primera vez tarda unos minutos. Cada corrida reemplaza las capturas anteriores, así que siempre ves el código actual.

Para cerrarlo, presiona `Ctrl+C` en la terminal. Ciérralo antes de volver a correr `./vitrina run`.

### El catálogo

- A la izquierda, **Todos** y las categorías: elige una para ver solo esos componentes.
- Arriba, el buscador (por nombre, tag o archivo) y los filtros **Ambas / Light / Dark**.
- Clic en un componente para abrirlo en el lienzo, con su versión de **Día** y de **Noche** lado a lado. Vuelve con **← categoría** o con `Esc`.
- Clic en la ruta del archivo para copiarla y buscarla en Xcode.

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

`./vitrina run` hace todo. Los pasos sueltos sirven para depurar o para CI.

| Comando | Qué hace |
| -- | -- |
| `./vitrina scan` | Busca los previews, genera `VitrinaGenerated.swift` en el target de tests y actualiza el script `vitrina`. Es lo que hace el clic derecho → **Vitrina** en Xcode. |
| `./vitrina record` | Los captura en el simulador. |
| `./vitrina build` | Arma el sitio en `.vitrina/site`. |
| `./vitrina serve` | Sirve el sitio. |
| `./vitrina run` | Todo lo anterior. |

Sin el script, los mismos comandos se corren con `python3 <ruta-a-Vitrina>/Tools/vitrina.py --path <carpeta-del-proyecto> run`.

Vitrina lee tu `.xcodeproj` en cada corrida (app, target de tests y scheme) y guarda todo en `.vitrina/`.

Las capturas se toman en un simulador propio, *Vitrina iPhone 17 Pro*, con el iOS más reciente que tengas instalado. Vitrina lo crea la primera vez, lo enciende sin abrir la app Simulator y lo apaga al terminar, así que no toca los simuladores con los que trabajas. Si la app Simulator ya está abierta, puede mostrar su ventana mientras captura.

## Problemas comunes

| Síntoma | Solución |
| -- | -- |
| `no encontré el paquete Vitrina de este proyecto` | Abre el proyecto en Xcode y compila una vez (`⌘B`) para que descargue el paquete. |
| `zsh: no such file or directory: ./vitrina` | Falta el paso 3 de la instalación: clic derecho en el proyecto → **Vitrina**. |
| `La captura no generó el manifiesto` | `VitrinaGenerated.swift` no está en el target de tests. Selecciónalo en Xcode y marca tu target de tests en *Target Membership*. |
| `'X' is inaccessible due to 'private' protection level` | El preview usa un tipo `private`; cámbialo a `internal`. |
| Aviso de `@Previewable` | Aún no se soporta; usa `.constant(...)`. |
| `El puerto 8787 está ocupado` | Hay otro catálogo abierto. Ve a esa terminal, presiona `Ctrl+C` y vuelve a correr `./vitrina run`. |
| `No hay simuladores de iOS` | Instala la plataforma iOS en Xcode (*Settings → Components*). |
| `No encontré un proyecto .xcodeproj` | Corre Vitrina en la carpeta del proyecto o usa `--path`. |
| `No hay una UIWindowScene activa` | Asigna tu app como *Host Application* del target de tests. |
| `Missing package product 'Vitrina'` | El paquete está abierto en otra ventana de Xcode. Ciérrala y usa *File → Packages → Reset Package Caches*. |

## Licencia

MIT
