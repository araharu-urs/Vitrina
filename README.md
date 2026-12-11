# Vitrina

![Vitrina: catálogo web de componentes SwiftUI](Docs/vitrina-flyer.jpg)

Catálogo web de tus componentes SwiftUI, generado desde tus `#Preview`, en Light y Dark.

**Requisitos:** iOS 15+ (iPhone y iPad), Xcode 16+, Python 3 (el de macOS). Sin dependencias externas ni archivos de configuración.

## Cómo se ve

Un solo comando busca los previews, los captura en el simulador y abre el catálogo:

![Vitrina en la terminal](Docs/Evidencia/01-terminal.png)

Cada componente aparece en Light y Dark, agrupado por categoría, con su archivo y línea:

![Catálogo de Vitrina](Docs/Evidencia/02-catalogo.png)

Al dar clic en un componente se abre en un lienzo, con Día y Noche lado a lado:

![Lienzo con una pantalla en Día y Noche](Docs/Evidencia/10-lienzo.png)

Los previews sin `.vitrina(...)` aparecen en **Sin clasificar**, y el interruptor de arriba los muestra u oculta:

![Sección Sin clasificar con su interruptor](Docs/Evidencia/12-sin-clasificar.png)

Más capturas (filtros, búsqueda y vista en celular) en [Docs/Evidencia](Docs/Evidencia/README.md).

## Primera vez en un proyecto

| Paso | Qué hacer | Dónde |
| -- | -- | -- |
| 1 | Agrega el paquete `https://github.com/araharu-urs/Vitrina.git`. Enlaza `Vitrina` a tu app y `VitrinaRecorder` a tus tests. | Xcode → *File → Add Package Dependencies…* |
| 2 | Agrega `.vitrina(category:)` al final de cada `#Preview` que quieras ver en el catálogo. La categoría es el grupo donde aparecerá: elige una de la lista (`.button`, `.text`, `.input`, `.container`, `.list`, `.navigation`, `.feedback`, `.media`, `.login`, `.screen`, `.other`) o escribe la tuya entre comillas, por ejemplo `"Tarjetas"`. | Tu código |
| 3 | Clic derecho en el ícono azul del proyecto → **Vitrina**. Crea el archivo `vitrina`; súbelo a git. | Xcode, panel izquierdo (`⌘1`) |

Agrega `.vitrina/` a tu `.gitignore`. Ahí Vitrina guarda las capturas y la compilación, que no deben subirse a git.

Los `#Preview` que no tengan `.vitrina(...)` también aparecen, en la sección **Sin clasificar** al final del catálogo. Si un preview usa algo `private` de su archivo, Vitrina no puede copiarlo: lo omite y te avisa en la terminal.

```swift
#Preview("Primario") {
    PrimaryButton(title: "Continuar")
        .vitrina(category: .button)        // de la lista
}

#Preview("Plan Pro") {
    PlanCard(plan: .pro)
        .vitrina(category: "Tarjetas")     // categoría propia
}
```

## Cada vez que quieras ver el catálogo

| Paso | Qué hacer | Dónde |
| -- | -- | -- |
| 1 | Actualiza a la última versión del paquete. | Xcode → *File → Packages → Update to Latest Package Versions* |
| 2 | Compila. | Xcode → `⌘B` |
| 3 | Corre Vitrina: `./vitrina run` | Terminal, en la carpeta del proyecto |

- Se abre el catálogo en tu navegador. Para cerrarlo, `Ctrl + C` en la terminal.
- Si agregas pantallas nuevas, repite esta tabla.

## El catálogo

- A la izquierda, **Todos** y las categorías: elige una para ver solo esos componentes.
- Arriba, el buscador (por nombre, tag o archivo), los filtros **Ambas / Light / Dark** y el interruptor **Sin clasificar**, que muestra u oculta los previews sin `.vitrina(...)`.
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
| `zsh: no such file or directory: ./vitrina` | Falta el paso 3 de *Primera vez en un proyecto*: clic derecho en el proyecto → **Vitrina**. |
| `La captura no generó el manifiesto` | `VitrinaGenerated.swift` no está en el target de tests. Selecciónalo en Xcode y marca tu target de tests en *Target Membership*. |
| `aviso: … usa X, que es private en su archivo; se omite` | El preview usa algo `private` o `fileprivate`. Cámbialo a `internal` para verlo en Vitrina. |
| `'X' is inaccessible due to 'private' protection level` | Vitrina no detectó el `private`. Cambia `X` a `internal`. |
| Aviso de `@Previewable` | Aún no se soporta; usa `.constant(...)`. |
| `El puerto 8787 está ocupado` | Hay otro catálogo abierto. Ve a esa terminal, presiona `Ctrl+C` y vuelve a correr `./vitrina run`. |
| `No hay simuladores de iOS` | Instala la plataforma iOS en Xcode (*Settings → Components*). |
| `No encontré un proyecto .xcodeproj` | Corre Vitrina en la carpeta del proyecto o usa `--path`. |
| `No hay una UIWindowScene activa` | Asigna tu app como *Host Application* del target de tests. |
| `Missing package product 'Vitrina'` | El paquete está abierto en otra ventana de Xcode. Ciérrala y usa *File → Packages → Reset Package Caches*. |

## Licencia

MIT
