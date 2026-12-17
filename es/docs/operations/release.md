---
title: Lanzamiento y actualizaciones
description: Documentación de versiones y actualizaciones derivada del código fuente para desarrolladores que mantienen, amplían, empaquetan o contribuyen a ASCII VJ Remix.
nav_order: 6
parent: Operaciones
lang: es
---

<a id="release-and-updates"></a>

# Lanzamiento y actualizaciones

Esta guía define el procedimiento mantenido de empaquetado, firma, publicación y actualización. Ejecute los comandos desde la raíz del repositorio. Consulte [Pruebas](/es/docs/operations/testing/#release-and-updater) para seleccionar las comprobaciones y [Seguridad](/es/docs/operations/security/#release-security-posture) para el modelo de seguridad de las publicaciones.

Las decisiones y pruebas específicas de la versión se guardan en [registros de publicación](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/docs/releases/README.md). Son instantáneas históricas, no el procedimiento de publicación actual.

<a id="distribution-notices-and-corresponding-source"></a>

## Avisos de distribución y código fuente correspondiente

El proyecto consumidor es responsable de las obligaciones de distribución. `scripts/stage_distribution_licenses.mjs` es el único responsable de preparar los recursos; la colección `resources/licenses` que genera se incluye y se muestra en el panel **Software licenses**, disponible sin conexión. El lector de escritorio abre únicamente ese documento fijo, incluidos los avisos añadidos durante el empaquetado de Linux; no es un lector general del sistema de archivos. El iframe no tiene permisos para scripts ni IPC. Los términos de los componentes son independientes del estado de las actualizaciones o el soporte de pago. Su hoja de estilo incluida funciona con la CSP de producción; no la sustituyas por estilos en línea ni relajes la política de seguridad de la aplicación para este documento.

`npm run licenses:stage` recopila antes de la compilación los avisos originales de la aplicación, fuentes tipográficas, componentes nativos, Platform y dependencias fijadas. Incluye un superconjunto conservador de las fuentes resueltas, incluidas las dependencias de compilación, sin afirmar que sea una SBOM mínima. `npm run licenses:sources` también crea un archivo tar de fuentes por versión y plataforma y un registro SHA-256 en `.compliance/artifacts`. Las fuentes completas del registro incluyen archivos MPL y avisos originales; el archivo de fuentes exacto y fijado de FFmpeg, el registro de configuración y los insumos de recompilación acompañan a sus binarios auxiliares y al archivo tar de fuentes. Las fuentes se generan a partir de las dependencias realmente instaladas según los archivos de bloqueo, no de archivos supuestos de la rama `main` de los proveedores.

Secuencia de publicación:

1. Prepara NDI/Syphon, compila FFmpeg a partir de su código fuente fijado e instala las dependencias fijadas de npm/Cargo. Prepara los avisos de dependencias antes de compilar la aplicación.
2. En el trabajo de empaquetado, crea el archivo de código fuente correspondiente y después genera el paquete.
3. En Linux, recopila los paquetes de código fuente de las versiones exactas instaladas de la distribución y los avisos completos de las bibliotecas incluidas, las fuentes e insumos de compilación revisados del runtime AppImage y los scripts de lanzamiento; actualiza los avisos y vuelve a empaquetar. Compila el runtime y prepara las herramientas fijadas con `node scripts/stage_appimage_runtime.mjs`; después establece `LDAI_RUNTIME_FILE` en la ruta absoluta de su salida para ambos paquetes. Consulta el [contrato de fuentes y compilación](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/third_party/appimage-runtime/README.md). El verificador compartido falla si cambian el runtime empaquetado o sus fuentes correspondientes.
4. `npm run check:distribution` extrae cada formato esperado de instalador y actualizador, compara los bytes de los avisos con el manifiesto de preparación, detecta cambios en las dependencias fijadas y bibliotecas AppImage desconocidas, y verifica los resúmenes criptográficos de los archivos de fuentes, la identidad de la versión y los manifiestos extraídos. Solo los archivos de fuentes verificados se copian a los recursos de la versión. `--sources-only` valida los archivos de fuentes localmente.
5. Publica las fuentes junto con la versión correspondiente, verifica sus URLs y hashes reales y mantén las fuentes accesibles independientemente del estado de la suscripción. Se siguen aplicando las verificaciones existentes de publicación, firma e instalación. Una ruta local o una URL generada en `SOURCES.md` no demuestra la disponibilidad pública.

No incorpores al repositorio los archivos de código fuente ni las colecciones de licencias generados. Conserva la licencia original contra la publicidad del directorio raíz. El material de demostración y pruebas es de dominio público según la [declaración registrada](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/media/PUBLIC-DOMAIN.md) del editor. El usuario decidió conservar VCR OSD Mono a la espera de pruebas de permiso de redistribución; se conserva la declaración de su autor, pero la autorización para versiones de pago sigue pendiente. Los términos específicos del componente NDI no deben restringir los derechos de FFmpeg, MPL u otros componentes.

Evidencia local del 4 de noviembre: compilación sin conexión y prueba básica del panel legal en el navegador; se verificaron 732 archivos de avisos y el manifiesto de fuentes de FFmpeg dentro de una aplicación de desarrollo de macOS con firma ad hoc; las pruebas de Rust pasaron. Esto no constituye aceptación de una versión notarizada, de instalación, de Windows/Linux ni de actualizaciones de pago. La auditoría inicial de la versión y la revisión de derechos pendiente se encuentran en la [revisión de distribución de pago](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/docs/proposals/paid-distribution-review.md).

<a id="evidence-and-release-records"></a>

## Evidencia y registros de versiones

Al recopilar evidencia de una versión, registre la versión exacta, el commit o la etiqueta, el nombre y hash del artefacto y la plataforma probada. Distinga estas etapas:

1. Metadatos de origen y comprobaciones locales.
2. Trabajos de CI para el commit exacto del candidato o de la etiqueta.
3. Artefactos empaquetados, firmas y bytes publicados.
4. Aceptación de aplicaciones instaladas y actualizadores frente a esos artefactos.
5. Resultados de interacción manual y hardware físico.

Una compilación o publicación correcta no demuestra aceptación en hardware físico. Registre el alcance de cualquier aplazamiento aprobado por el responsable y enlace la comprobación pendiente desde [Pruebas](/es/docs/operations/testing/#hardware-and-platform-checks) y la [Hoja de ruta](/es/docs/reference/roadmap/#distribution-and-platform-validation).

Cree los registros de cada versión en `docs/releases/`, indique la fecha y la etapa de evidencia y añádalos al [índice de versiones](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/docs/releases/README.md). Conserve las filas pendientes como evidencia histórica; no las marque como aprobadas solo porque después se publicó una versión. Las guías de usuario y arquitectura describen el comportamiento mantenido, y el [Registro de cambios](/es/docs/reference/changelog/) conserva el historial de versiones.

<a id="release-workflow"></a>

## Flujo de trabajo de lanzamiento

Las compilaciones de escritorio ASCII VJ Remix deben permanecer independientes en tiempo de ejecución. El actualizador Tauri es una ruta en línea intencional: la aplicación de producción lo invoca una vez en segundo plano durante el inicio y cuando el usuario solicita una nueva verificación manual. Una verificación de inicio actual o fallida permanece en silencio. La descarga, la instalación y el reinicio siguen siendo acciones explícitas del usuario a través del control Update existente.

Las publicaciones se realizan mediante `.github/workflows/release-desktop.yml`. La matriz compila y verifica los artefactos de macOS, Windows y Linux, genera fragmentos del manifiesto del actualizador, los combina en `latest.json` y sube los instaladores, paquetes de actualización, firmas y `latest.json` a GitHub Releases. La compilación usa la etiqueta `v*` solicitada, de modo que los artefactos corresponden al código etiquetado y no a cambios posteriores de `main`.

`.github/workflows/auto-version-release.yml` automatiza la ruta de lanzamiento común. Cuando `package.json`, `package-lock.json`, `src-tauri/Cargo.toml`, `src-tauri/tauri.conf.json` o `CHANGELOG.md` cambian en `main`, valida que las versiones de la aplicación coincidan con `npm run release:version:check`, crea `vX.Y.Z` cuando esa etiqueta aún no existe y envía el flujo de trabajo de la versión de escritorio con esa etiqueta. Si la etiqueta ya existe, omite el envío de la versión para que las inserciones repetidas no sobrescriban accidentalmente una versión publicada.

<a id="preparing-a-candidate-without-publishing"></a>

## Preparar una versión candidata sin publicarla

Sincroniza la versión en `package.json`, ambas entradas raíz de `package-lock.json`, `src-tauri/Cargo.toml`, la entrada de la app en `Cargo.lock` y `src-tauri/tauri.conf.json`. Añade una sección de versión sin publicar al registro de cambios y un registro de lanzamiento con la matriz probada y los requisitos pendientes. Ejecuta `npm run release:version:check` y `npm run release:secrets:check:public`, prepara las bibliotecas nativas y después ejecuta `npm run check:release` y las pruebas específicas del cambio.

Sube una rama de función o lanzamiento y abre una solicitud de cambios en borrador para ejecutar Desktop CI y generar los instaladores de desarrollo de Windows/Linux. Mantén el borrador hasta que pasen las pruebas que bloquean la publicación o el responsable registre un aplazamiento concreto. Integrar un cambio de versión en `main` activa la publicación: cuando Desktop CI pasa en ese commit exacto, la automatización crea la etiqueta y publica la versión. Una solicitud de preparación por sí sola no autoriza integrar, etiquetar ni activar el flujo de publicación. Registra la evidencia de firma pública, instaladores y actualizador solo después de ejecutar esas etapas.

Las ramas de publicación prueban la [cola incluida](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/docs/releases/RELEASE_1.4.0.md#bundled-youtube-queue) en entornos desechables de integración continua. La subida de instaladores permanece desactivada durante las pruebas. Mantén `ASCILINE_YOUTUBE_RELEASE=1` tanto al compilar Rust para producción como al empaquetar la aplicación. Verifica los archivos de código fuente de cada plataforma junto con los instaladores. Al actualizar Python para Windows, verifica los paquetes firmados de binarios y fuentes de MSYS2, compara el resumen de PKGBUILD con el archivo .BUILDINFO de cada paquete y actualiza juntos el inventario de archivos, los hashes y las licencias. Excluye del paquete la biblioteca CRT del sistema Windows.

Para actualizar el catálogo de avisos de Deno, extrae el archivo de la versión fijada y ejecuta `python3 scripts/collect_deno_notices.py PATH_TO_Cargo.lock CACHE_DIR third_party/youtube/Deno-Dependencies.txt.gz` con Python 3.11 o posterior en el equipo de revisión. Inspecciona las entradas sin correspondencia y verifica las versiones de las dependencias, los avisos de V8 y TypeScript, los árboles de código etiquetados y la lista de fuentes de Python según los requisitos y el archivo uv.lock de yt-dlp. Actualiza los [hashes de los archivos de entrada](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/third_party/youtube/inputs.json) después de la revisión. Solo quienes mantienen el proyecto necesitan Python para este paso.

<a id="updater-signing"></a>

## Firma del actualizador

El actualizador consulta este manifiesto en GitHub Releases:

```text
https://github.com/aindaco1/ascii-vj-remix/releases/latest/download/latest.json
```

Los paquetes de actualización se firman con un par de claves minisign. La clave pública está versionada en `src-tauri/tauri.conf.json`. La clave privada debe almacenarse como secreto de GitHub Actions con el nombre `TAURI_SIGNING_PRIVATE_KEY`; nunca debe incluirse en el repositorio. La clave cifrada actual también requiere `TAURI_SIGNING_PRIVATE_KEY_PASSWORD`.

La clave pública actual se generó con una clave protegida por contraseña:

```bash
npm run tauri -- signer generate --ci -w /private/tmp/ascii-vj-remix-updater.key -p "$(cat /private/tmp/ascii-vj-remix-updater.password)"
```

En este entorno local, se espera la clave privada generada en `/private/tmp/ascii-vj-remix-updater.key` y su contraseña en `/private/tmp/ascii-vj-remix-updater.password`. Nunca incluya ninguno de estos archivos en el repositorio.

Configure/verifique la clave del actualizador con GitHub CLI:

```bash
npm run updater:secret:check
npm run updater:secret:set
npm run release:secrets:check
npm run release:secrets:check:public
```

El script secreto del actualizador pasa valores a `gh secret set` a través de la entrada estándar, no como argumentos de línea de comandos. Utilice `-- --repo owner/repo` o `-- --key /path/to/key` después del script npm si los valores predeterminados son incorrectos.

`release:secrets:check:public` requiere la firma del actualizador y la preparación para la certificación notarial del ID del desarrollador macOS. La ruta de lanzamiento actual de Windows publica artefactos de vista previa sin firmar y no requiere secretos de firma de Windows.

<a id="local-packaging-and-app-identity"></a>

## Empaquetado local e identidad de la aplicación

El script de compilación de FFmpeg reintenta la descarga desde la URL oficial y, si la transferencia falla, recurre al servidor espejo de archivos de MacPorts. Ambas rutas exigen el mismo SHA-256 fijado antes de extraer el archivo. Al establecer `ASCILINE_FFMPEG_URL`, se usa exclusivamente esa fuente y se desactiva el recurso al servidor espejo.

Para paquetes locales con actualizador deshabilitado, use los [comandos del colaborador](/es/docs/development/contributing/#common-commands). En macOS, siga [Permisos durante el desarrollo](/es/docs/development/contributing/#macos-permissions-during-development) para una firma de desarrollo estable.

El empaquetado con la configuración de producción también requiere la clave del actualizador. No instale ese paquete para pruebas locales de permisos.

La configuración base conserva `bundle.macOS.signingIdentity = "-"` para los valores predeterminados de empaquetado portátil, pero los comandos locales normales colocan la capa `src-tauri/tauri.dev.conf.json` para cambiar el nombre y el identificador de la aplicación y deshabilitar las actualizaciones de producción. Las versiones públicas de macOS utilizan `src-tauri/tauri.notarized.conf.json` y fallan si faltan las credenciales de firma y certificación de ID del desarrollador.

<a id="macos-release-signing"></a>

## macOS Firma de lanzamiento

La identidad de firma pública establecida es **Developer ID Application: Volver Health LLC (PWT3Q52LZ2)**. El 4 de noviembre de 2026, la firma y la evaluación de Gatekeeper de la aplicación pública 1.3.2 instalada confirmaron esta identidad y su confianza notarizada. El propietario confirmó que se conservaría para el trabajo de licencias. El certificado Apple Development de la aplicación de desarrollo también pertenece al equipo `PWT3Q52LZ2`. Mantén la identidad de firma de la versión separada del nombre del editor legal, Fumblers LLC dba Dust Wave; esta continuidad de firma no modifica esa decisión sobre el editor.

La versión mínima de macOS compatible se define en `bundle.macOS.minimumSystemVersion`, dentro de `src-tauri/tauri.conf.json` (13.0). Los scripts de Tauri/Cargo y de compilación de FFmpeg la usan como `MACOSX_DEPLOYMENT_TARGET`; el script de los binarios auxiliares también establece los flags de versión mínima del compilador y del enlazador. Compilar con el SDK de Xcode 27 no debe elevar silenciosamente ese mínimo a la versión del sistema usado para compilar.

`check:ffmpeg-resources` inspecciona los comandos de carga Mach-O que indican la versión mínima de macOS. `check:bundle` contrasta `LSMinimumSystemVersion`, el ejecutable de la app y los binarios auxiliares de macOS de los nuevos paquetes con el mismo mínimo. Si fallan estas comprobaciones, recompila los binarios auxiliares antiguos. Estos metadatos verifican el empaquetado; aún hacen falta pruebas en macOS 13 para demostrar la compatibilidad de las API con ese sistema.

La configuración de compilación release de Cargo conserva los símbolos de las dependencias usadas al compilar. Esto evita el error de dyld de macOS 27 `mis-aligned LINKEDIT string pool` al cargar macros procedimentales de Rust; `E0463` puede ocultar el error del cargador. La configuración no modifica la optimización ni la eliminación de símbolos del ejecutable distribuido.

La firma y certificación de ID de desarrollador requieren membresía del Programa de Desarrolladores de Apple, una aplicación de ID de desarrollador base64 `.p12`, su contraseña, una contraseña de llavero CI y credenciales API de App Store Connect o credenciales de notarización de ID de Apple. Verifique la preparación o cargue las credenciales de la API de App Store Connect con:

```bash
npm run release:secrets:check:notarized
npm run release:secrets:set:macos -- \
  --certificate /path/to/developer-id-application.p12 \
  --certificate-password-file /path/to/p12-password.txt \
  --api-key ABCDE12345 \
  --api-issuer 00000000-0000-0000-0000-000000000000 \
  --api-key-file /path/to/AuthKey_ABCDE12345.p8
```

También se admiten credenciales de ID de Apple:

```bash
npm run release:secrets:set:macos -- \
  --certificate /path/to/developer-id-application.p12 \
  --certificate-password-file /path/to/p12-password.txt \
  --apple-id-file /path/to/apple-id-email.txt \
  --apple-password-file /path/to/app-specific-password.txt \
  --apple-team-id TEAMID12345
```

Cuando se omite `--keychain-password-file`, el script genera una contraseña de llavero temporal aleatoria y la almacena en `KEYCHAIN_PASSWORD`.

<a id="windows-signing-tooling"></a>

## Windows Herramientas de firma

El repositorio contiene una ruta de Azure Artifact Signing inactiva en `src-tauri/tauri.windows-signed.conf.json`, que invoca `src-tauri/windows-artifact-sign.cmd`; ese contenedor llama `scripts/windows_artifact_sign.ps1`. Esto firma los artefactos Windows antes de que Tauri cree firmas de actualización. La ruta de lanzamiento actual de Windows no utiliza esta configuración y publica artefactos de vista previa de Windows sin firmar. Configure los valores de Azure solo después de que la firma Windows esté habilitada como política de lanzamiento:

```bash
npm run release:secrets:set:windows -- \
  --client-id "<app-client-id>" \
  --tenant-id "<tenant-id>" \
  --client-secret-file /path/to/azure-client-secret.txt \
  --endpoint "https://<region>.codesigning.azure.net/" \
  --account "<signing-account-name>" \
  --certificate-profile "<certificate-profile-name>"
node scripts/check_github_release_secrets.mjs --require-windows-signing
```

El asistente almacena `AZURE_CLIENT_SECRET` como un secreto de acciones GitHub y los demás ID de Azure como variables del repositorio GitHub. El secreto del cliente de Azure es el único secreto de firma Windows requerido; manténgalo fuera del historial de shell y de los registros de chat. La selección de proveedores y la implementación de la firma Windows siguen siendo decisiones de la hoja de ruta; las herramientas inactivas no describen la postura de distribución actual.

<a id="native-video-runtime-packaging"></a>

## Empaquetado de bibliotecas de video nativo

Ejecuta `npm run video-io:stage` antes de las pruebas y compilaciones de escritorio. La integración continua lo ejecuta en cada tarea de compilación y empaquetado. `check:video-io-resources` verifica la versión y el hash de NDI y sus avisos, incluido el archivo completo de licencias de terceros del SDK. macOS incluye NDI y Syphon en Contents/Frameworks para que Tauri firme el código anidado antes de firmar la aplicación. Windows y Linux empaquetan NDI en resources/video-io para la arquitectura correspondiente. Los paquetes deb y rpm de Linux declaran ALSA para el audio y Avahi para la detección en red. Prueba ambos formatos en contenedores limpios, ya que los paquetes de desarrollo instalan esas bibliotecas en los equipos de compilación. Si usas AppImage, consulta la [configuración del sistema](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/docs/USER_GUIDE.md#linux-ndi-sources-do-not-appear). Incluye los avisos y los datos de procedencia de las versiones fijadas en los instaladores y los archivos de actualización. No distribuyas encabezados del SDK, NDI Tools ni programas de ejemplo del SDK como dependencias de la aplicación.

El acuerdo fijado de NDI 6.4.0 y los avisos obligatorios para el usuario final se revisaron durante la implementación; conserva sus términos de componente independientes y la atribución y el enlace de NDI. Los metadatos de copyright del paquete Tauri proporcionan la declaración de marca registrada necesaria al diálogo nativo About predeterminado; el enlace Video I/O lleva la misma atribución. El acuerdo del instalador Apple de 6.4.0 coincide byte por byte con el acuerdo revisado de 6.3.2. Consulta la [página de licencias del proveedor](https://docs.ndi.video/all/developing-with-ndi/sdk/licensing). Vuelve a comprobar el acuerdo completo y los hashes de los archivos antes de redistribuir públicamente; detente si cambia una suma de comprobación del proveedor. Conserva la licencia BSD de Syphon. Verifica la carga de bibliotecas dinámicas firmadas, el contenido de los instaladores, el comportamiento de los permisos de red y el firewall en una instalación limpia, y la entrada y salida reales después de las actualizaciones. La evidencia de aceptación publicada y las afirmaciones no verificadas sobre plataformas o dispositivos se registran en el [registro de la versión 1.3.0](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/docs/releases/RELEASE_1.3.0.md).

<a id="build-and-package"></a>

## Construir y empaquetar

Elija las comprobaciones en [Pruebas: Lanzamiento y Actualización](/es/docs/operations/testing/#release-and-updater). Las anulaciones de directorios de compilación locales están documentadas en [Guía del colaborador: configuración inicial](/es/docs/development/contributing/#first-time-setup).

Las compilaciones locales de lanzamiento ejecutan `npm run ffmpeg:build-sidecar` antes de `npm run check:release`. La CI de publicación conserva el código oficial fijado de FFmpeg 8.1.2, la promoción de descargas completas, el SHA-256 del código fuente, los protocolos de red desactivados y las comprobaciones de recursos compatibles con LGPL, pero compila ese runtime en paralelo con `tauri build --no-bundle`. Exige que el flujo `Desktop` del push a main para el commit exacto haya pasado y entrega ambos resultados a los trabajos de empaquetado como artefactos inmutables con una retención de un día. Antes de que `tauri bundle` lo empaquete sin recompilar, se verifica el binario restaurado de la app contra su commit, plataforma, versión, tamaño en bytes y SHA-256. Las compilaciones del runtime siguen siendo sin conexión; el trabajo aislado de FFmpeg ejecuta solo las comprobaciones de FFmpeg, y el trabajo de empaquetado prepara y valida el conjunto completo de runtimes FFmpeg/NDI/Syphon antes de crear el paquete. Las descargas de artefactos Unix restauran el permiso de ejecución de `ffmpeg` y `ffprobe` antes de comprobar los insumos del lanzamiento, porque las transferencias ZIP restablecen los permisos. Se siguen verificando los hashes del runtime y la disponibilidad de entradas de cámara. La CI puede descargar código oficial durante la compilación de lanzamiento, pero la app empaquetada nunca descarga FFmpeg, códecs ni recursos del renderizador durante la ejecución.

<a id="published-artifact-acceptance"></a>

## Aceptación de artefactos publicados

Después de publicar, el flujo ejecuta `scripts/smoke_tauri_release_install.mjs` en macOS, Windows y Linux. Descarga los artefactos de GitHub Releases para detectar archivos faltantes, URL incorrectas en `latest.json`, errores de estructura del instalador, un control Update oculto o descargas firmadas defectuosas. En macOS también extrae paquetes de actualización consecutivos; exige que el DMG contenga la aplicación real, el enlace exacto a `/Applications` y los metadatos de Finder revisados de Tauri; valida el DMG descargado y la aplicación montada; exige el requisito designado estable de producción; realiza una sustitución real mediante el actualizador; y valida la identidad resultante. La subida de una publicación no reemplaza los bytes de artefactos ya publicados para la misma etiqueta.

Si un ejecutor posterior a la publicación expone un defecto en las herramientas de aceptación, corrija las herramientas y ejecute el flujo de trabajo `Release Acceptance` con la etiqueta inmutable existente. Reutiliza los bytes publicados sin reconstruir ni reemplazar activos.

La prueba de actualización entre versiones usa por defecto `ASCILINE_UPDATER_SMOKE_MIN_VERSION=0.9.0`. Las versiones antiguas `0.1.x` usaban una clave de firma incompatible: pueden conservarse como historial, pero no sirven como punto de partida criptográfico para actualizar a la línea actual.

<a id="ci-smoke-hooks"></a>

### Puntos de entrada para pruebas de humo en CI

Estos puntos de entrada permanecen inactivos salvo que se habiliten explícitamente mediante variables de entorno.

- `ASCILINE_DESKTOP_SMOKE=launch`: prueba de inicio acotada que genera un informe.
- `ASCILINE_DESKTOP_SMOKE=updater-ui`: requiere que los controles de producción empaquetados Update y Reports permanezcan visibles después de la inicialización y requiere que la lectura duplicada del backend de la barra superior esté ausente.
- `ASCILINE_CRASH_REPORT_SMOKE=submit`: prueba de aceptación exclusiva de producción. Rechaza la ejecución si ya hay un informe pendiente o la preferencia está en `off`, captura un único informe predefinido y saneado, lo envía mediante el relay de Rust y exige que la cola vuelva a quedar vacía.
- `ASCILINE_UPDATER_SMOKE=download`: comprueba `latest.json`, descarga el paquete de actualización firmado, verifica su firma, escribe un informe y sale.
- `ASCILINE_UPDATER_SMOKE=install`: descarga y verifica el paquete de actualización, escribe un informe de preinstalación e invoca la ruta del instalador de Tauri.
- `ASCILINE_UPDATER_SMOKE_FORCE_FROM_VERSION`: registra el salto forzado de la versión anterior utilizado por CI.

El verdadero salto de actualización basado en aplicaciones necesita una versión anterior que ya contenga `ASCILINE_UPDATER_SMOKE=install`. Las versiones anteriores a v0.1.5 solo pueden participar en la instalación directa y la descarga del actualizador.


<a id="source-material"></a>

## Material de origen

Esta página se genera a partir del material fuente de ASCII VJ Remix. Fuentes primarias:
- [docs/RELEASING.md](https://github.com/aindaco1/ascii-vj-remix/blob/a14c4091e11f5539ea2296419327fdb351fd18e3/docs/RELEASING.md)
