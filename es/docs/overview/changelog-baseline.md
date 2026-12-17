---
title: Base de la versión
description: Documentación básica de lanzamiento derivada del código fuente para desarrolladores que mantienen, amplían, empaquetan o contribuyen a ASCII VJ Remix.
nav_order: 3
parent: Resumen
lang: es
---

<a id="release-baseline"></a>

# Base de la versión

La versión actual es **1.4.0**. El [Registro de cambios](/es/docs/reference/changelog/) contiene el historial completo de versiones.

[Descargar v1.4.0](https://github.com/aindaco1/ascii-vj-remix/releases/tag/v1.4.0).

Consulte las [Funciones](/es/docs/overview/features/) para conocer los controles actuales y los [registros de publicación del repositorio principal](https://github.com/aindaco1/ascii-vj-remix/blob/bb2ffed1e84cc57ad78e30550c0129f155f5e1ef/docs/releases/README.md) para la validación y cobertura de plataformas de cada versión.



<a id="140-release-notes"></a>

## Notas de la versión 1.4.0

- Activa **3D touch** en Space / Motion. Gira la cámara, desplázala o ajusta el zoom sobre una cuadrícula de columnas o mosaicos flotantes cuya altura depende del brillo. Activa Hole, Bump, Repel, Ripple, Blast y Melt en la vista previa o con el teclado.
- **Copy as ASCII text** copia un fotograma de glifos con sus caracteres Unicode, espacios y saltos de línea. Si falla el acceso al portapapeles, copia el texto seleccionado en el diálogo.
- Pega el enlace de un video, una lista de reproducción o un canal de YouTube en **Source → YouTube**. Remix reproduce una copia local mientras prepara el siguiente clip. Una barra en movimiento indica que la carga sigue en curso. La cola empieza con sonido y recuerda durante la sesión si lo silencias. Si al navegador le falta un códec para MP4, el FFmpeg incluido decodifica la imagen y el sonido.
- Consulta los nuevos avisos de las herramientas auxiliares en **Software licenses**.
- Pausa y reanuda los videos desde **Source**, donde también puedes silenciar el audio y ajustar el volumen. Pop Out muestra el fotograma completo aunque el video y la pantalla tengan proporciones distintas.
- En Windows, Pop Out puede mostrar el video mientras la GPU prepara las escenas procedurales en segundo plano.
- Los clips que usan FFmpeg muestran los últimos fotogramas del búfer antes de detenerse o repetirse. Cambiar Target FPS mantiene la velocidad de reproducción.
- Stream procesa en orden los paquetes adaptativos y descarta el trabajo de sesiones anteriores. Sigue siendo una función de desarrollo.

Consulta el [registro de la versión 1.4.0](https://github.com/aindaco1/ascii-vj-remix/blob/bb2ffed1e84cc57ad78e30550c0129f155f5e1ef/docs/releases/RELEASE_1.4.0.md).



<a id="source-material"></a>

## Material de origen

Esta página se genera a partir del material fuente de ASCII VJ Remix. Fuentes primarias:
- [CHANGELOG.md](https://github.com/aindaco1/ascii-vj-remix/blob/bb2ffed1e84cc57ad78e30550c0129f155f5e1ef/CHANGELOG.md)
