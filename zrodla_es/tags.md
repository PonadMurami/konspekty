# Etiquetas de los esquemas (`sphinx_tags`)

Este archivo es una **lista de etiquetas canónicas** usadas en los esquemas (`.rst`) mediante la directiva:

```rst
.. tags:: categoria|identificador|Etiqueta, categoria|identificador|Etiqueta
```

## Reglas

- **Formato**: minúsculas, palabras unidas por guiones (`-`).
- **Separación**: por comas (formato requerido por `sphinx_tags`).
- **Sintaxis de una etiqueta**: `categoria|identificador|Etiqueta`, donde la categoría es `contenido`, `metodo` o `tipo` (ej. `contenido|espiritu-santo|Espíritu Santo`).
- **Identificador vs etiqueta**:
  - **Identificador** de la etiqueta es el texto entre backticks (ej. `espiritu-santo`) — mantengámoslo en **ASCII** (sin caracteres especiales), ya que es una clave técnica (enlaces/URL, compatibilidad de herramientas).
  - **Etiqueta** (ej. "Espíritu Santo") es solo para humanos — puede contener caracteres especiales.
- **Eje del encuentro (¡lo más importante!)**: etiquetamos solo lo que es el **eje** del encuentro (tema/método principal), no el fondo.
  - Si el tema aparece "de paso" (ej. hay oración al inicio, pero el encuentro no es sobre oración) — **no añadas** esa etiqueta.
  - Para métodos: añade la etiqueta del método solo si es una **herramienta clave de trabajo** en el encuentro (y no simplemente "hablamos").
- **Selección**: usualmente **3–8 etiquetas** por archivo:
  - 1–3 etiquetas de contenido (de qué trata el encuentro)
  - 1–3 etiquetas de método (cómo trabajamos)
  - 0–2 etiquetas de tipo/carácter
  - (opcional) 1 etiqueta auxiliar
- **No etiquetamos nombres de ciclos de retiro** (esto ya se deduce de la estructura de directorios en `zrodla_es/`).

## Contenido (de qué trata)

- `resurreccion` — Resurrección
- `espiritu-santo` — Espíritu Santo
- `iglesia` — Iglesia
- `comunidad` — Comunidad
- `unidad` — Unidad
- `amor` — Amor
- `servicio` — Servicio
- `libertad` — Libertad
- `responsabilidad` — Responsabilidad
- `vocacion` — Vocación
- `mision` — Misión
- `discernimiento` — Discernimiento
- `voluntad-de-dios` — Voluntad de Dios
- `decisiones` — Decisiones
- `deseos` — Deseos
- `busqueda` — Búsqueda
- `identidad` — Identidad
- `pecado` — Pecado
- `conversion` — Conversión
- `relaciones` — Relaciones
- `comunicacion` — Comunicación
- `palabra-de-dios` — Palabra de Dios
- `antiguo-testamento` — Antiguo Testamento
- `oracion` — Oración
- `espiritualidad` — Espiritualidad
- `eucaristia` — Eucaristía
- `madurez` — Madurez
- `esperanza` — Esperanza
- `reino-de-dios` — Reino de Dios
- `verdad` — Verdad
- `cruz` — Cruz
- `tiempo` — Tiempo
- `apertura` — Apertura
- `tradiciones-judias` — Tradiciones judías


## Métodos activos (cómo trabajamos)

- `preguntas-para-compartir` — Preguntas para compartir
- `discusion` — Discusión
- `mapa-mental` — Mapa mental
- `trabajo-espacial` — Trabajo espacial
- `trabajo-plastico` — Trabajo plástico
- `trabajo-con-texto` — Trabajo con texto
- `trabajo-con-imagen` — Trabajo con imagen
- `trabajo-en-grupos` — Trabajo en grupos
- `trabajo-con-definicion` — Trabajo con definición
- `trabajo-con-simbolos` — Trabajo con símbolos
- `trabajo-con-musica` — Trabajo con música

## Tipo / carácter del encuentro

- `formativo` — Formativo
- `evangelizador` — Evangelizador
- `de-integracion` — De integración
- `taller` — Taller
- `biblico` — Bíblico
- `de-oracion` — De oración
- `mistagogico` — Mistagógico
