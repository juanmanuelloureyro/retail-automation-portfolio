<p align="center">
  <img src="assets/hero.svg" alt="Automatización y datos para retail multicanal" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Playwright" src="https://img.shields.io/badge/Playwright-scraping-2EAD33?style=for-the-badge&logo=playwright&logoColor=white">
  <img alt="SQLite" src="https://img.shields.io/badge/SQLite-historial-003B57?style=for-the-badge&logo=sqlite&logoColor=white">
  <img alt="WooCommerce" src="https://img.shields.io/badge/WooCommerce-WordPress-96588A?style=for-the-badge&logo=woocommerce&logoColor=white">
</p>

# Automatización de operaciones para un retail de instrumentos musicales

**Juan Manuel Loureyro** · Argentina · 2026

Pyme de retail que vende instrumentos y audio profesional en su local, en su tienda online y en los **marketplaces de cuatro bancos**. El catálogo es de miles de artículos y el sistema de gestión es un programa de escritorio **sin API**.

Acá cuento lo que construí para que esos canales dejen de controlarse a ojo: un sistema que audita los cuatro bancos solo, procesos de carga masiva que reemplazan la carga producto por producto, y los controles y mejoras de la tienda web.

<p align="center">
  <img src="assets/corrida-en-vivo.gif" alt="Una corrida del control de bancos, animada" width="100%">
  <br><sub>Recorrido completo en video: <a href="assets/demo-portfolio.mp4">assets/demo-portfolio.mp4</a> (50 s)</sub>
</p>

---

## Resumen de impacto

| | Antes | Después |
|---|---|---|
| **Control de los 4 bancos** | Revisión manual de cada vitrina, página por página (más de 500 publicaciones) | Un doble clic: el programa lee las 4 vitrinas, compara contra el ERP y genera tablero + Excel. También corre programado |
| **Riesgo de sobreventa** | Se detectaba cuando el cliente ya había comprado | Alerta explícita: *"publicado en el banco con depósito en cero"* |
| **Precios por banco** | Cada banco con su recargo, reglas por marca y excepciones, calculado de cabeza | El motor calcula el precio esperado y marca el desvío en % con tolerancia configurable |
| **Historial** | No existía: el ERP no informa ingresos de mercadería | Base SQLite con una "foto" de cada lectura y cada movimiento |
| **Carga de precios y altas en bancos** | A mano, producto por producto | CSV de carga masiva validado, con instructivo para el operador |
| **Web vs ERP** | Sin control sistemático | Control periódico con dos cortes (antes y después de la sincronización) |

**Orden de magnitud *(estimado, no medido)*:** una revisión completa de las vitrinas llevaba unas **8 a 10 horas** a mano y hoy son **5 a 15 minutos** de corrida más revisar las alertas; un lote de ~50 productos pasó de **una jornada** a **un par de horas** con la verificación incluida.

---

## Proyectos

### 1. Control de Bancos: auditoría automática de stock y precios en 4 marketplaces ⭐
<img src="assets/arquitectura-control-bancos.svg" alt="Arquitectura del control de bancos" width="100%">

Un sistema en Python que **lee las vitrinas públicas** de los cuatro bancos (sin login ni captcha), las cruza contra el informe de stock del ERP y avisa **solo cuando hay algo para corregir**.

- **4 lectores distintos**, uno por plataforma: VTEX (API de catálogo), PrestaShop (variable JS incrustada en la página), Avenida (API JSON con respaldo de navegador) y Avenida con otro frente (JSON embebido en cada ficha).
- **Motor de reglas:** recargo por banco, reglas por marca, excepciones con motivo y tolerancia configurable.
- **6 tipos de alerta de stock** (sobreventa, descuadre, venta perdida, no publicado, inconsistente entre bancos, sin match) y 2 de precio.
- **Control de plausibilidad:** una lectura que no se puede creer se descarta y se avisa, en lugar de llenar el tablero de alertas falsas.
- **Salidas:** tablero HTML, parte diario en Excel, panel de control local y aviso por Telegram (opcional).
- **Más de 30 versiones en pocas semanas**, cada una con su nota de qué se rompió y cómo se verificó.
- **Pruebas:** de punta a punta con datos falsos y un simulacro que levanta una tienda de mentira con el maquetado real.

💻 [Fragmento de código](ejemplos/01_control_de_canales.py)

<img src="assets/tablero-demo.gif" alt="Recorrido del tablero con datos simulados" width="100%">
<sub>Tablero de muestra con datos simulados. <a href="assets/tablero-demo.mp4">Ver en video</a>.</sub>

### 2. Pipelines de carga masiva de productos
<img src="assets/pipeline-carga.svg" alt="Pipeline de carga masiva" width="100%">

Procesos reproducibles para dar de alta y actualizar productos en **WooCommerce** y en los marketplaces bancarios a partir de una lista de SKU y del export del ERP: formato de columnas, encoding, reglas de impuestos y de precio, productos variables y checklist de verificación.

💻 [Fragmento de código](ejemplos/02_carga_masiva.py)

### 3. Control web ↔ ERP
Control periódico de la tienda WooCommerce contra el sistema de gestión: productos huérfanos de un lado o del otro, stock que no sincroniza, "gestionar inventario" sin tildar en variaciones y, lo más importante, **productos que siguen a la venta en la web pero ya fueron eliminados del sistema**.

💻 [Fragmento de código](ejemplos/03_cruce_web_erp.py)

### 4. Tienda online: diagnóstico y mejoras en WordPress + WooCommerce
Diagnóstico de un carrito roto por la caché, aislamiento de un bug del plugin de filtros con reporte al fabricante, rediseño de la portada en un bloque HTML con CSS encapsulado, flujo de pruebas en staging y estandarización de fichas (SEO, imágenes WebP, impuestos, medidas).

📝 [Criterio de diagnóstico](ejemplos/04_cache_y_staging.md)

### 5. Asistente de WhatsApp con IA (arquitectura)
Diseño de un asistente de primer contacto que hace 1 o 2 preguntas, ofrece 3 opciones por rango de precio y deriva a una persona con todo el contexto. Stack: n8n + Claude API + WhatsApp Cloud API + Supabase.

<img src="assets/arquitectura-chatbot.svg" alt="Arquitectura del asistente" width="100%">

📝 [Estructura del prompt y flujo](ejemplos/05_asistente_whatsapp.md)

### 6. Análisis comercial y procesos de soporte
Comparativa de procesadores de pago, inteligencia de precios contra la competencia, procesamiento de imágenes en lote con Python, campañas a instituciones e instructivos de operación.

💻 [Fragmento de código](ejemplos/06_imagenes_en_lote.py)

---

## Stack

`Python` · `Playwright` · `requests` · `openpyxl` · `SQLite` · `Pillow` · `rembg` · `HTML/CSS/JS` · `WordPress` · `WooCommerce` · `PrestaShop` · `VTEX` · `Telegram Bot API` · `Programador de tareas de Windows` · `n8n` · `Supabase` · `Claude API`

## Cómo trabajo

- **Leer antes de construir.** Cada plataforma se relevó con una "sonda" que guarda el HTML y el JSON crudos. Los lectores se escribieron contra esos archivos reales y no contra suposiciones.
- **Nada se adivina.** Si un dato no se pudo medir, se marca "sin medir". Si un banco no se pudo leer, el tablero lo dice arriba de todo en lugar de mostrar alertas falsas.
- **Mirar y avisar.** El sistema no modifica nada en los canales: detecta, y una persona corrige sabiendo exactamente qué.
- **Versionado y trazabilidad.** Cada versión trae una nota en lenguaje llano: qué se rompió, con qué datos se encontró y cómo se verificó el arreglo.
- **Pensado para quien opera.** Un ejecutable, instructivos paso a paso y planillas con colores y acciones cortas.
- **IA como copiloto.** Trabajé con Claude (Anthropic) como asistente de programación. Yo definí los requisitos y las reglas del negocio, relevé las plataformas, probé en producción y validé cada resultado.

---

<details>
<summary><b>English summary</b></summary>

Operations automation for a multichannel musical-instrument retailer in Argentina (thousands of SKUs, four bank marketplaces, a WooCommerce store and a desktop ERP with no API).

- **Bank Marketplace Monitor** (Python, Playwright, SQLite): reads four public storefronts built on different platforms (VTEX, PrestaShop, Avenida) without logging in, reconciles stock and prices against the ERP's per-warehouse report, applies per-bank pricing rules and raises overselling, stock-mismatch and price-deviation alerts. Output: HTML dashboard, daily Excel report, local control panel and optional Telegram notifications. Schedulable through Windows Task Scheduler. More than 30 documented releases in a few weeks, with end-to-end tests and a mock-store harness.
- **Bulk product-load pipelines** for WooCommerce, PrestaShop and Avenida (CSV schemas, encodings, tax rules, variable products).
- **Web ↔ ERP reconciliation**, WordPress/WooCommerce troubleshooting (cache, plugins, staging workflow) and an AI WhatsApp assistant design (n8n + Claude API + Supabase).
</details>

---

<sub>Los nombres, cifras y ejemplos de este repositorio son ilustrativos. El tablero, las capturas y los videos usan datos simulados, y los fragmentos de código son versiones simplificadas para mostrar la idea.</sub>
