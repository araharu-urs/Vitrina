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

**2. Solo la primera vez, crea el script `vitrina`** desde Xcode:

1. Abre el navegador de archivos, el panel de la izquierda (`⌘1`).
2. Hasta arriba está el ícono azul con el nombre de tu proyecto. Es el proyecto, no una carpeta.
3. Haz clic derecho sobre ese ícono. Al final del menú aparecen las herramientas de tus paquetes: elige **Vitrina** (según la versión de Xcode puede decir `vitrina` o `VitrinaPlugin`).
4. Si Xcode pregunta en qué target correrlo, marca el de tu app y presiona **Run**.
5. Si aparece *Allow Command to Change Files?*, presiona **Allow Command to Change Files**. Vitrina necesita ese permiso para escribir sus archivos.
6. Comprueba en la terminal, desde la carpeta del proyecto, que `ls` muestre un archivo `vitrina` junto a tu `.xcodeproj`.

Súbelo a git y nadie más del equipo tendrá que repetir este paso.

Si no encuentras el menú, créalo desde la terminal. La ruta es larga, pero solo se usa esta vez:

```bash
python3 ~/Library/Developer/Xcode/DerivedData/<TuApp>-*/SourcePackages/checkouts/Vitrina/Tools/vitrina.py scan
```

**3. Genera el catálogo** desde la carpeta de tu proyecto:

```bash
./vitrina run
```

Esto es lo que pasa:

1. Busca tus previews y muestra cuántos encontró: `· 10 previews →`.
2. Compila y captura cada componente en Light y Dark en su propio iPhone, *Vitrina iPhone 17 Pro*, en segundo plano. No cierres la terminal. La primera vez crea ese iPhone y tarda unos minutos.
3. Arma el sitio y abre tu navegador en `http://127.0.0.1:8787`.

El script busca solo el paquete Vitrina de tu proyecto, ya sea que lo instalaste por URL o como paquete local.

**4. Usa el catálogo:**

- A la izquierda, **Todos** y las categorías: elige una para ver solo esos componentes. Arriba, el buscador (por nombre, tag o archivo) y los filtros **Ambas / Light / Dark**.
- Clic en un componente para abrirlo en el lienzo, con su versión de **Día** y de **Noche** lado a lado. Vuelve con **← categoría** o con `Esc`.
- Clic en la ruta del archivo para copiarla y buscarla en Xcode.

Para cerrarlo, presiona `Ctrl+C` en la terminal.

## Actualizar

### Cuando agregas o cambias pantallas y componentes

1. Marca los previews nuevos con `.vitrina(category:)`, como en el paso 1 de *Uso*.
2. Si el catálogo anterior sigue abierto, ve a su terminal y presiona `Ctrl+C`.
3. Desde la carpeta del proyecto:
   ```bash
   ./vitrina run
   ```

Vitrina vuelve a buscar los previews y reemplaza todas las capturas anteriores, así que el catálogo siempre muestra el código actual. No hace falta compilar en Xcode ni repetir el paso 2. Si ya tenías la pestaña del catálogo abierta, recárgala.

### Cuando sale una versión nueva de Vitrina

Recompilar tu app no actualiza Vitrina: el script usa la copia del paquete que Xcode descargó.

1. Si el catálogo sigue abierto, presiona `Ctrl+C` en su terminal.
2. En Xcode: *File → Packages → Update to Latest Package Versions*.
3. Revisa en el panel izquierdo, en *Package Dependencies*, que Vitrina muestre la versión nueva.
4. Compila una vez (`⌘B`).
5. Corre `./vitrina run`.

Si la versión no cambia, usa *File → Packages → Reset Package Caches* y repite desde el paso 2.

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
| `zsh: no such file or directory: ./vitrina` | Falta el paso 2: clic derecho en el proyecto → **Vitrina**. |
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
