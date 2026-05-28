# 🐍 Plataforma Interactiva de POO (Componente Práctico)

Esta aplicación web interactiva y gamificada ha sido desarrollada como componente práctico para la asignatura de **Ingeniería de Software**. Su objetivo es transformar el compendio teórico de Programación Orientada a Objetos (POO) en un entorno de aprendizaje dinámico inspirado en metodologías ágiles de estudio (estilo Duolingo).

La plataforma cuenta con **19 bloques de aprendizaje** divididos en tres niveles (Principiante, Intermedio y Avanzado), desafíos prácticos con análisis de código simulado y cuestionarios interactivos con acumulación de experiencia (XP) persistente.

---

## 📋 Tabla de Contenidos
1. [Arquitectura del Proyecto](#1-arquitectura-del-proyecto)
2. [Requisitos Previos e Instalación](#2-requisitos-previos-e-instalación)
3. [Pasos para la Exposición en el Laboratorio](#3-pasos-para-la-exposición-en-el-laboratorio)
4. [Conceptos Clave para Responder al Ingeniero](#4-conceptos-clave-para-responder-al-ingeniero)
5. [Guía de Solución de Problemas Comunes (Failsafes)](#5-guía-de-solución-de-problemas-comunes-failsafes)

---

## 1. Arquitectura del Proyecto

El sistema aplica el principio de **separación de responsabilidades**, centralizando los datos y automatizando la interfaz:

* `app.py`: El motor en **Flask** (Python) que gestiona el enrutamiento lógico (`/learning`, `/bloque/<id>`, `/nosotros`, `/contacto`) y procesa dinámicamente los datos.
* `contenido.json`: La base de datos centralizada del proyecto. Contiene toda la teoría en formato HTML, la estructura de niveles y las preguntas de opción múltiple.
* `templates/`: Carpeta que almacena los moldes visuales estructurados con **Tailwind CSS**:
    * `base.html`: Contiene la estructura global (Navbar, footer, menú de navegación y estilos de scroll).
    * `learning.html`: El Dashboard general que renderiza dinámicamente los bloques disponibles o bloqueados.
    * `bloque.html`: Plantilla parametrizada que dibuja dinámicamente el marco teórico y el cuestionario interactivo de cualquier bloque.
    * `nosotros.html` & `contacto.html`: Vistas institucionales y de soporte técnico.

---

## 2. Requisitos Previos e Instalación

El proyecto incluye un archivo `requirements.txt` que actúa como la "lista de compras" automatizada de las dependencias necesarias.

### Pasos para instalar en una computadora nueva:
1. Asegúrate de tener Python instalado.
2. Abre la terminal o consola de comandos en la carpeta raíz del proyecto.
3. Ejecuta el comando para instalar todas las dependencias de golpe:
   ```bash
   pip install -r requirements.txt

3. Pasos para la Exposición en el Laboratorio
Para encender la plataforma frente al docente, sigue estrictamente este orden:

Abre la carpeta del proyecto en tu editor (ej. VS Code).
Abre una terminal integrada y ejecuta el servidor web:

Bash
python app.py
En la terminal verás un mensaje indicando que el entorno local está activo. Abre tu navegador web e ingresa a:
http://127.0.0.1:5000 o http://localhost:5000

4. Conceptos Clave para Responder al Ingeniero
Si el docente evalúa el código o hace preguntas de arquitectura, estas son tus respuestas técnicas de respaldo:

¿Cómo añades nuevos bloques en vivo (Test)?
"Ingeniero, la plataforma es 105% dinámica. Si deseo añadir el Bloque 20, solo debo registrar el ID "20" en el nivel correspondiente dentro de contenido.json y estructurar sus llaves de datos abajo. Las plantillas HTML no se tocan. Si un bloque está registrado en los niveles pero aún no tiene teoría escrita, el sistema maneja la excepción automáticamente y lo muestra con un candado de 🔒 Bloqueado temporalmente en el inicio."

¿Cómo persisten los puntos de XP si no usas Base de Datos SQL?
"Utilizo LocalStorage a través de JavaScript. Los puntos ganados en los cuestionarios se guardan directamente en la memoria del navegador del usuario, permitiendo que la experiencia se mantenga acumulada de forma persistente incluso si se refresca la página o se navega entre diferentes bloques."

¿Por qué un solo archivo JSON en lugar de múltiples archivos por bloque?
"Para cumplir con el principio DRY (Don't Repeat Yourself) y optimizar el rendimiento. Un solo archivo JSON centralizado evita conexiones e instrucciones repetidas de apertura/cierre en el disco duro, y permite que el Dashboard de inicio conozca el estado de todos los módulos de un solo viaje, facilitando el control de los candados de navegación."

¿Cómo mantienes la indentación exacta del código de Python en la web?
"Mediante el uso de la etiqueta HTML <pre> combinada con la propiedad CSS white-space: pre;. Esto le ordena al navegador respetar fielmente cada salto de línea (\n) y los espacios de sangría que caracterizan la sintaxis de Python."

5. Guía de Solución de Problemas Comunes (Failsafes)
Error: ModuleNotFoundError: No module named 'flask'

Causa: Las librerías no están instaladas en esa máquina.

Solución: Ejecuta pip install -r requirements.txt para instalarlas de inmediato.

El código se sale de las cajas oscuras o desforma la pantalla

Solución: El archivo base.html cuenta con una regla global en su etiqueta <style> que fuerza la propiedad overflow-x: auto !important;. Esto crea una barra de desplazamiento horizontal discreta si un comentario o línea de Python es demasiado largo, blindando la simetría visual.

El cuestionario marca respuestas correctas como incorrectas (Falsos Negativos)

Causa: JavaScript es estricto comparando tipos de datos (===) y en el JSON algunos índices de "correcta" podrían ser texto "1" o número 1.

Solución: La lógica de bloque.html limpia y estandariza los datos aplicando la función parseInt(..., 10) a ambas variables antes de realizar la validación, garantizando que la evaluación sea 100% precisa.

Modificas el JSON o el HTML pero la página se ve igual en el navegador

Solución: El navegador guarda en caché los estilos y scripts antiguos. Limpia la caché presionando Ctrl + F5 (o Cmd + Shift + R en Mac) para forzar una recarga limpia del servidor.

Molde de Archivo Json
"NÚMERO_DE_BLOQUE": {
  "titulo": "Bloque NÚMERO: Nombre del Tema",
  "badge": "Principiante o Intermedio o Avanzado",
  "teoria_html": "<p class='font-semibold text-white'>Subtítulo de Teoría</p><p>Explicación del compendio aquí...</p>",
  "ejercicios": [
    {
      "id": "ejNÚMERO_1",
      "tipo": "codigo",
      "tag": "Ejercicio 1 · Código Python",
      "enunciado": "Descripción de lo que hace el ejercicio",
      "boton_texto": "Ver Código",
      "codigo": "def mi_funcion():\n    print('Línea por línea')",
      "terminal": "$ python codigo.py\nResultado en consola"
    }
  ],
  "cuestionario": [
    {
      "pregunta": "¿Pregunta del mini-test tipo Duolingo?",
      "opciones": [
        "Opción incorrecta 1",
        "Opción correcta (recuerda que el índice empieza en 0)",
        "Opción incorrecta 2"
      ],
      "correcta": 1,
      "xp": 50
    }
  ]
}

Molde de teoria
"teoria_html": "
<p class='font-semibold text-white'>¿Qué es el constructor?</p>
<p>El constructor es un <strong>método especial</strong> que se ejecuta automáticamente cuando se crea un objeto. En Python se escribe <code>__init__</code> y su propósito es inicializar el objeto con sus datos iniciales.</p>

<p class='font-semibold text-white mt-4'>¿Qué es <code>self</code>?</p>
<p><code>self</code> representa al objeto actual. Permite guardar atributos dentro de ese objeto específico, por eso cada instancia puede tener sus propios valores.</p>

<div class='bg-teal-955/40 border-l-4 border-teal-500 p-3 rounded-r-lg my-2 font-medium text-teal-300'>
Ejemplo básico: cada objeto creado con <code>__init__</code> puede tener valores distintos.
</div>

<p class='font-semibold text-white mt-4'>Constructor con validación</p>
<p>El constructor puede validar datos, evitando crear objetos con valores inválidos. Por ejemplo, impedir que un precio sea negativo.</p>

<p class='font-semibold text-white mt-4'>Parámetros por defecto</p>
<p>Se pueden definir valores iniciales opcionales. Si no se pasan, se asigna un valor por defecto.</p>

<p class='font-semibold text-white mt-4'>Constructor alternativo con <code>@classmethod</code></p>
<p>Permite crear objetos a partir de otras estructuras, como diccionarios, devolviendo una instancia lista para usar.</p>

<p class='font-semibold text-white mt-4'>Puntos clave</p>
<ul class='list-disc pl-5 space-y-1'>
  <li><code>__init__</code> inicializa objetos al momento de crearse.</li>
  <li>Se ejecuta automáticamente; no hay que llamarlo.</li>
  <li>Usa <code>self</code> para guardar atributos dentro del objeto.</li>
  <li>No retorna valores.</li>
  <li>Puede recibir parámetros y definir valores por defecto.</li>
  <li>Puede validar datos antes de guardarlos.</li>
  <li>Si no se define, Python crea uno vacío internamente.</li>
</ul>
"

💡 Tips para cuando te toque modificarlo a mano:
Los saltos de línea internos: Nota cómo al final de cada línea de HTML dentro de la propiedad puse un \n. Esto le dice al navegador que salte de línea cuando dibuje la estructura.

Las comillas: Todo el HTML de adentro usa comillas simples (') para las clases de Tailwind (class='space-y-6'). Así no chocan con las comillas dobles (") obligatorias del JSON exterior.

Las comillas dentro del código Python: Si dentro del bloque <pre> necesitas poner un texto en Python con comillas, escápalas usando la barra invertida (\"Hola\") tal como se ve en el ejemplo de print(\"Hola Mundo\").
