# hugo-sqlite-proto

Prototipo didáctico: **Hugo** genera HTML estático desde Markdown y **SQLite** trabaja
**solo en tiempo de build** (indexar y agregar). En producción: ficheros estáticos, nada más.

Continuación de la práctica
[P1.2 — Tu mini sitio web con Hugo](https://www.librebits.info/2asir/iaw/mini-sitio-web-con-hugo/).

**Mi demo en vivo:** [aitorespinosa123.github.io/hugo-sqlite-proto](https://aitorespinosa123.github.io/hugo-sqlite-proto/)

**Demo original:** [fp-bits.github.io/hugo-sqlite-proto](https://fp-bits.github.io/hugo-sqlite-proto/)

## Hugo build

El generador de sitios web estático [Hugo](https://gohugo.io/documentation)
construye las páginas web HTML, CSS y JavaScript.

El comando `hugo server` detecta cambios en `content/` y `layouts/`
y reconstruye el sitio automáticamente.

## Idea (Unix: cada pieza hace una cosa)

```
content/*.md --> tools/index.py --> build/site.db
                                          |
                                          +--> static/search.json --> Navegador
                                          |
                                          +--> data/tags.json --> Hugo
                                          |
                                          +--> data/words.json --> Footer

                              Hugo --> public/ --> GitHub Pages
```

`build/`, `static/search.json`, `data/tags.json` y `data/words.json`
están en `.gitignore`: se regeneran en cada build.

## Requisitos

- [Hugo](https://gohugo.io/installation/) (versión estándar).
- Python 3.8+ (biblioteca estándar: sqlite3, json, re).
- make.
- SQLite3 CLI (para comprobar la base de datos desde la terminal).

## Uso

```bash
make                # Muestra la ayuda
make serve          # Servidor local sin borradores
make serve-drafts   # Servidor local con borradores
make build          # Genera la web definitiva en public/
make check          # Valida los tres archivos JSON
make clean          # Elimina los archivos generados
make check-invites  # Invitaciones pendientes (gh CLI)
```

Acceso local desde Windows mediante el reenvío de puertos de VirtualBox:

http://127.0.0.1:1313/

## Estructura

```
content/                    Publicaciones Markdown con YAML
layouts/                    Plantillas de Hugo
layouts/index.html          Página principal
layouts/partials/footer.html Pie de página
static/search.js            Buscador JavaScript
static/style.css            Estilos CSS
tools/index.py              Markdown -> SQLite -> JSON
build/site.db               Base de datos generada
data/tags.json              Contador de etiquetas
data/words.json             Contador de palabras
static/search.json          Índice de búsqueda
Makefile                    Automatización de comandos
.github/workflows/deploy.yml Despliegue automático
```

## Dónde mirar

- **SQL como generador de JSON:** Q_SEARCH, Q_TAGS y Q_WORDS
  en tools/index.py (JSON1, GROUP BY, COUNT y SUM).
- **Datos de build en plantillas:** .Site.Data.tags y
  .Site.Data.words.total.
- **Búsqueda sin servidor:** static/search.js
  (fetch, filter, normalize, map, reduce y sort).

## Ejercicios originales

1. Añade un post con tags: [sql] y comprueba cómo cambia
   el conteo de etiquetas en la home.
2. Hugo server -D muestra el borrador, pero la búsqueda
   no lo encuentra. Añade un flag --drafts a tools/index.py.
3. Añade una tabla words(url, n) con el número de palabras
   de cada post y muestra el total en el pie.
4. Cambia la búsqueda para ordenar los resultados por
   número de coincidencias (sigue siendo una función pura).
5. Despliega public/ con rsync a tu VPS o con GitHub Pages.
   ¿Qué proceso corre en el servidor? (Ninguno de tuyos).

## Límites a propósito (KISS)

tools/index.py entiende front matter YAML simple
(clave: valor y tags: [a, b]); no TOML ni listas multilínea.

Para algo más serio, usa una biblioteca de YAML:
aquí lo importante es el flujo.

## Entregable

Haz un fork (o clona y crea tu propio repo) de este proyecto,
resuelve los ejercicios que quieras de los de arriba
(no hace falta hacerlos todos) y haz varios commits
a medida que avanzas.

La práctica se considera entregada en el momento en que
invitas al profesor (usuario de GitHub fenix011) como
colaborador de tu repositorio.

[Invitar a colaboradores a un repositorio personal](https://docs.github.com/es/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository).

No hace falta sFTP ni capturas: con la invitación aceptada,
el profesor ya puede clonar tu repo y revisarlo.

---

# RUBRICA DE CALIFICACIÓN

## Criterios de contenido (10 puntos)

### Implementación técnica — 7 puntos

| Criterio | Peso | Qué se valora |
|---|---|---|
| Entorno funcionando | 1p | make serve, make build y make check corren sin errores |
| Ejercicios resueltos | 3p | Al menos 2 de los 5 ejercicios propuestos funcionando |
| Comprensión del flujo | 2p | Se entiende cómo encajan tools/index.py, SQLite, JSON y Hugo |
| Calidad del código añadido | 1p | Estilo coherente con el proyecto, funciones puras y nombres claros |

### Más allá de lo técnico — 3 puntos

| Criterio | Peso | Qué se valora |
|---|---|---|
| Aportación propia | 1p | Algo más allá del mínimo pedido |
| Documentación del cambio | 1p | El README o un commit explica qué se ha hecho y por qué |
| Entregable completo y verificable | 1p | Invitación a fenix011 aceptada, repo clonable y commits reales |

## Convención en vivo vs. online, con matiz de git log

- **10/10:** demo en vivo en el aula y git log con trabajo real incremental, varios commits, marcas de tiempo separadas y mensajes descriptivos.
- **Intermedio (hasta 9/10):** sin demo en vivo, pero con esa misma evidencia en el git log.
- **Tope 7/10:** sin demo en vivo y sin evidencia en el git log.

## Escala orientativa

- **Excelente (9-10):** varios ejercicios resueltos y funcionando, código claro, demo en vivo y/o git log con evidencia real.
- **Notable (7-8.9):** 2+ ejercicios resueltos y funcionando, algún detalle menor.
- **Suficiente (5-6.9):** el entorno corre pero los ejercicios resueltos son mínimos o tienen fallos.
- **Insuficiente (<5):** el entorno no llega a funcionar (make build falla) o no hay ningún ejercicio resuelto.

## Lista de comprobación rápida

```bash
git clone https://github.com/<alumno>/<repo>.git
cd <repo>
make check && make build
git log --format='%h %ad %s' --date=iso | head -20
```

## Plantilla de feedback

```
## Feedback
- Qué ha ido bien: …
- A mejorar: …
- ¿Has pensado en usar git desde la terminal para hacer
  los cambios... a lo Pro? ;-)
```

"Recuerda ... KISS!" :-)

---

# Trabajo realizado - Aitor Espinosa (2º ASIR)

## SGBD - P1.1: Hugo + SQLite

He completado los cinco ejercicios propuestos en la práctica,
además de una aportación propia para facilitar el trabajo
con borradores.

### Estado de los ejercicios

| Ejercicio | Estado |
|---|---|
| 1. Nueva publicación con etiqueta SQL | Completado |
| 2. Incluir borradores en la búsqueda | Completado |
| 3. Contador de palabras mediante SQLite | Completado |
| 4. Ordenación por número de coincidencias | Completado |
| 5. Despliegue mediante GitHub Pages | Completado |
| Aportación propia: serve-drafts | Completado |

Los ejercicios 3 y 4 y la corrección del despliegue se han
realizado posteriormente a la entrega inicial, el 26 de
noviembre de 2026.

## Preparación del entorno

He utilizado Ubuntu con Python 3.8 y Hugo 0.68.3.

Para que el proyecto funcionara con mi versión de Hugo,
he renombrado hugo.toml a config.toml y he adaptado
layouts/index.html para utilizar .Site.Data.tags.

Trabajo desde Windows utilizando una máquina virtual Ubuntu
en VirtualBox.

He configurado el reenvío del puerto TCP 1313 para acceder
al servidor Hugo desde Windows.

He comprobado que make serve, make check, make clean y
make build funcionan correctamente.

---

## Ejercicio 1 - Nueva publicación con SQL

He creado el archivo:

```
content/posts/sql-en-mi-web.md
```

Con la etiqueta:

```yaml
tags: [sql]
```

Al ejecutar make check, el indexador pasó de 4 a 5
páginas indexadas.

También comprobé que apareció la etiqueta sql con
contador 1 en la página principal.

Esto demuestra que las etiquetas se actualizan
automáticamente al generar el índice.

### Comprobaciones

- La publicación aparece en la página principal.
- La etiqueta sql aparece con contador 1.
- El buscador encuentra la nueva publicación.
- SQLite genera automáticamente el contador de etiquetas.

---

## Ejercicio 2 - Incluir borradores en la búsqueda

He modificado tools/index.py para añadir la opción --drafts.

Anteriormente, Hugo podía mostrar los borradores mediante
hugo server -D, pero el indexador seguía excluyéndolos.

Ahora podemos elegir si queremos incluirlos en el índice.

### Comprobaciones

```bash
python3 tools/index.py
```

Resultado: 5 páginas indexadas.

```bash
python3 tools/index.py --drafts
```

Resultado: 6 páginas indexadas.

En el modo normal, al buscar "secreto" aparece el mensaje
"Sin resultados".

En el modo borradores aparece la publicación
"Esto es un borrador".

De esta forma coinciden los contenidos que muestra Hugo
con los que encuentra el buscador.

---

## Ejercicio 3 - Contador de palabras con SQLite

He añadido una nueva tabla llamada words a la base
de datos build/site.db.

```sql
CREATE TABLE words (
  url TEXT PRIMARY KEY REFERENCES posts(url),
  n INTEGER NOT NULL
);
```

La tabla almacena la URL de cada publicación y el número
de palabras de su contenido.

He añadido la función count_words() en tools/index.py:

```python
def count_words(text):
    return len(text.split())
```

La función cuenta las palabras del contenido convertido
previamente a texto plano.

Se cuentan únicamente las publicaciones de content/posts/,
sin incluir los metadatos YAML ni la página Acerca de.

### Consulta SQL

Para calcular el total utilizo SUM(n):

```sql
SELECT json_object('total', COALESCE(SUM(n), 0))
FROM words;
```

El resultado se exporta automáticamente a:

```
data/words.json
```

### Comprobación de SQLite

```bash
sqlite3 -header -column build/site.db "SELECT * FROM words;"
```

Resultados obtenidos:

| Publicación | Palabras |
|---|---:|
| Búsqueda sin servidor | 37 |
| Hola, Hugo | 52 |
| SQL en mi página web | 58 |
| SQLite solo en tiempo de build | 67 |
| TOTAL | 214 |

También he ejecutado:

```bash
sqlite3 build/site.db "SELECT SUM(n) FROM words;"
```

Resultado:

```
214
```

El archivo data/words.json contiene:

```json
{"total":214}
```

### Mostrar el resultado en Hugo

He modificado layouts/partials/footer.html para mostrar
el contador de palabras:

```html
<p class="meta">Total de palabras de las publicaciones: {{ .Site.Data.words.total }}</p>
```

El contador aparece en el pie de página y se actualiza
automáticamente al regenerar el índice.

No se introduce el número manualmente.

### Integración con el Makefile

También he actualizado:

- make check: valida data/words.json.
- make clean: elimina data/words.json.
- .gitignore: evita versionar el JSON generado y los
  archivos temporales de Python.

### Resultado con borradores

| Modo | Total de palabras |
|---|---:|
| make serve | 214 |
| make serve-drafts | 233 |

El borrador contiene 19 palabras adicionales.

Al volver al modo normal, el contador vuelve a 214.

---

## Ejercicio 4 - Ordenar búsquedas por coincidencias

He modificado static/search.js para ordenar los resultados
del buscador por número de coincidencias.

Anteriormente, el buscador filtraba las publicaciones,
pero no las ordenaba por relevancia.

Ahora cada página obtiene una puntuación según el número
de apariciones de los términos buscados.

### Funciones añadidas

- countMatches(): cuenta las apariciones de un término.
- score(): calcula el total de coincidencias.
- search(): filtra y ordena los resultados de mayor a menor.

La búsqueda utiliza filter(), map() y sort():

```javascript
return posts
  .filter(matches(ts))
  .map(post => ({ ...post, score: score(post, ts) }))
  .sort((a, b) => b.score - a.score);
```

La función sigue siendo pura porque no modifica las
publicaciones originales ni accede directamente al DOM.

La ordenación se realiza sobre un nuevo array.

También he añadido el número de coincidencias al lado
de cada resultado para comprobar visualmente que funciona.

La búsqueda conserva el funcionamiento anterior:

- No distingue mayúsculas de minúsculas.
- No distingue palabras con tilde y sin tilde.
- Busca en título, etiquetas y contenido.
- Permite buscar varios términos.
- Exige que aparezcan todos los términos buscados.

Las coincidencias se cuentan como apariciones de
subcadenas, por ejemplo, sql también coincide con sqlite.

### Ejemplo de búsqueda: hugo

| Resultado | Coincidencias |
|---|---:|
| Hola, Hugo | 4 |
| Acerca de | 2 |
| SQL en mi página web | 1 |
| SQLite solo en tiempo de build | 1 |

### Ejemplo de búsqueda: sql

| Resultado | Coincidencias |
|---|---:|
| SQL en mi página web | 5 |
| SQLite solo en tiempo de build | 3 |
| Búsqueda sin servidor | 1 |
| Acerca de | 1 |

### Pruebas realizadas

He comprobado manualmente el funcionamiento desde
el navegador de Windows.

| Búsqueda | Resultado | Estado |
|---|---|---|
| hugo | Ordenación por coincidencias | OK |
| HUGO | Mismos resultados que en minúsculas | OK |
| sql | Publicaciones ordenadas correctamente | OK |
| búsqueda | Encuentra dos resultados | OK |
| busqueda | Mismos resultados que con tilde | OK |
| hugo sqlite | Encuentra páginas con ambos términos | OK |
| zzzzzz | Sin resultados | OK |
| secreto | Borrador excluido en modo normal | OK |

**Resultado: 8 de 8 pruebas superadas.**

### Problema de caché del navegador

Durante las pruebas, el navegador seguía utilizando
una versión anterior del archivo search.js.

He solucionado el problema añadiendo un identificador
de versión en layouts/index.html:

```html
<script src="{{ "search.js" | relURL }}?v=2" defer></script>
```

De esta forma el navegador descarga la nueva versión
del JavaScript.

Después he repetido las comprobaciones y el buscador
funciona correctamente.

---

## Ejercicio 5 - Despliegue mediante GitHub Pages

He publicado la web en:

https://aitorespinosa123.github.io/hugo-sqlite-proto/

Inicialmente, GitHub Pages mostraba el README del
repositorio en lugar de la web generada por Hugo.

Para solucionarlo he cambiado el método de publicación
a GitHub Actions.

También he corregido la dirección baseURL de config.toml
para utilizar la URL de mi propio repositorio.

### Automatización del despliegue

He creado el archivo:

```
.github/workflows/deploy.yml
```

Este workflow se ejecuta automáticamente cuando
se suben cambios a la rama main.

El proceso realiza las siguientes operaciones:

1. Descarga el repositorio.
2. Instala Hugo, Python y Make.
3. Configura GitHub Pages.
4. Ejecuta make check.
5. Ejecuta make build.
6. Comprueba los archivos generados.
7. Publica el contenido de public/.

### Funcionamiento

```
git push
   |
GitHub Actions
   |
make check
   |
make build
   |
public/
   |
GitHub Pages
```

He comprobado que las fases build y deploy finalizaron
correctamente en el primer despliegue corregido.

La web publicada muestra las publicaciones, las etiquetas
y el buscador, en lugar del README.

Los ejercicios posteriores se han subido también a main.
Queda comprobar el último despliegue público.

### ¿Qué proceso corre en el servidor?

No hay ningún proceso propio de Hugo, Python o SQLite
ejecutándose de forma permanente en producción.

GitHub Pages únicamente sirve los archivos estáticos
generados durante el build.

La búsqueda se realiza mediante JavaScript en el navegador.

---

## Aportación propia - Comando serve-drafts

He añadido un nuevo comando al Makefile para facilitar
las pruebas con borradores:

```bash
make serve-drafts
```

Este comando ejecuta automáticamente:

```bash
python3 tools/index.py --drafts
hugo server -D --bind 0.0.0.0 --port 1313 --baseURL http://localhost:1313/
```

De esta forma puedo comprobar los borradores y buscarlos
desde el navegador utilizando un único comando.

### Comprobación del modo borradores

- Aparece la publicación "Esto es un borrador".
- El buscador encuentra la palabra "secreto".
- Aparece la etiqueta secreto con contador 1.
- El contador de palabras aumenta de 214 a 233.

Para generar la web definitiva se sigue utilizando:

```bash
make build
```

Este comando vuelve a generar los datos sin borradores.

---

## Funcionamiento de Hugo y SQLite

El proceso completo funciona de la siguiente manera:

1. Los contenidos se escriben en archivos Markdown.
2. El front matter YAML contiene los metadatos.
3. tools/index.py lee los archivos y sus etiquetas.
4. SQLite almacena los contenidos, etiquetas y palabras.
5. SQL genera los archivos JSON.
6. Hugo utiliza los JSON para construir la web.
7. GitHub Actions publica la carpeta public/.
8. JavaScript realiza las búsquedas en el navegador.

### Tablas de SQLite

| Tabla | Función |
|---|---|
| posts | Almacena las publicaciones |
| tags | Almacena las etiquetas |
| words | Almacena el número de palabras de cada post |

### Archivos JSON generados

| Archivo | Función |
|---|---|
| static/search.json | Índice utilizado por el buscador |
| data/tags.json | Número de publicaciones por etiqueta |
| data/words.json | Número total de palabras |

SQLite solo se utiliza durante la construcción de la web.

La fuente de la verdad sigue siendo el contenido Markdown
con sus metadatos YAML.

Si eliminamos build/site.db, podemos reconstruir la
base de datos a partir de los archivos originales.

No necesitamos ningún servidor de bases de datos en
producción.

---

## Comprobaciones finales

| Comprobación | Resultado |
|---|---|
| make clean | OK |
| make check | OK |
| make build | OK |
| make serve | OK |
| make serve-drafts | OK |
| Generación de los tres JSON | OK |
| Tabla words en SQLite | OK |
| Contador normal: 214 palabras | OK |
| Contador con borradores: 233 palabras | OK |
| Ocho pruebas del buscador | OK |
| Primer despliegue corregido en GitHub Pages | OK |
| Verificación pública de los últimos cambios | Pendiente |

## Historial de cambios

He utilizado Git desde la terminal para realizar
los cambios mediante commits descriptivos.

Algunos de los últimos commits son:

- 5a1a522: automatización del despliegue de Hugo.
- 5d668dd: ejercicio 3, contador de palabras con SQLite.
- a139049: ejercicio 4, ordenación por coincidencias.

El historial completo puede consultarse mediante:

```bash
git log --oneline
```

---

## Conclusión

Con esta práctica he aprendido a combinar Hugo, Markdown,
YAML, Python, SQLite, JSON y JavaScript para construir
una web estática con funcionalidades de búsqueda.

He completado los cinco ejercicios propuestos y añadido
una aportación propia para facilitar las pruebas con
borradores.

También he aprendido a automatizar la publicación de
la web mediante GitHub Actions.

La principal ventaja de esta arquitectura es que
podemos utilizar SQLite para organizar y consultar
información sin necesitar una base de datos en producción.

**Autor:** Aitor Espinosa Gómez

**Curso:** 2º ASIR

**Módulo:** Sistemas de Gestión de Bases de Datos

**Última actualización:** 26/11/2026
