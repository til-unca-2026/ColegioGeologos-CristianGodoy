# Manual de Usuario y Presentación del Producto Final

## Sistema Web Institucional y de Gestión — Colegio de Geólogos de Catamarca

| Campo | Detalle |
| --- | --- |
| **Proyecto** | Plataforma Web Institucional y de Gestión del Colegio de Geólogos de Catamarca |
| **Sitio en producción** | https://colegiogeologoscatamarca.onrender.com/ |
| **Institución académica** | Universidad Nacional de Catamarca (UNCA) — Tecnicatura Universitaria en Diseño de Software |
| **Asignatura** | Trabajo de Inserción Laboral |
| **Autor** | Cristian Godoy |
| **Versión del documento** | 1.0 — Entrega Final |
| **Destinatarios** | Público general, Profesionales Matriculados, Colaboradores y Administradores del Colegio |

---

## Cómo usar este documento

Este documento cumple un **doble propósito**:

1. **Presentación del resultado final del proyecto:** ofrece una visión completa de los módulos construidos, las reglas de negocio implementadas y el alcance funcional entregado en producción.
2. **Manual de usuario modular por rol:** permite que cada tipo de usuario vaya directamente a la sección correspondiente a sus tareas sin necesidad de leer funciones que no utiliza.

### Guía rápida de lectura según tu perfil

| Si sos… | Empezá por… |
| --- | --- |
| **Visitante / Público general** | [Sección 2 — Portal Institucional y Directorio Público](#2-portal-institucional-y-directorio-público) |
| **Profesional Matriculado** | [Sección 3 — Acceso y Seguridad](#3-acceso-al-sistema-y-seguridad-de-la-cuenta) y [Sección 4 — Guía del Matriculado](#4-guía-del-matriculado) |
| **Colaborador (Prensa y Difusión)** | [Sección 3 — Acceso y Seguridad](#3-acceso-al-sistema-y-seguridad-de-la-cuenta) y [Sección 5 — Guía del Colaborador](#5-guía-del-colaborador) |
| **Administrador del Colegio** | [Sección 3 — Acceso y Seguridad](#3-acceso-al-sistema-y-seguridad-de-la-cuenta) y [Sección 6 — Guía del Administrador](#6-guía-del-administrador) |

---

## 1. Presentación del Sistema y Visión General

### 1.1. ¿Qué resuelve la plataforma?

La plataforma web del **Colegio de Geólogos de Catamarca** centraliza en un único entorno digital:

- La **presencia institucional pública** (historia, autoridades vigentes, noticias, capacitaciones, servicios profesionales, beneficios, bolsa de trabajo y normativa descargable).
- La **fe pública registral** mediante un **Directorio Público de Profesionales Matriculados**, con búsqueda, filtrado por especialidad y visualización clara del estado de matrícula (*Activa*, *Suspendida* o *Baja*), respetando la privacidad de datos personales conforme a la **Ley 25.326**.
- La **autogestión del matriculado**, que puede consultar su legajo profesional y decidir de manera independiente si publica o no su correo electrónico y su teléfono.
- La **operación administrativa integral** desde un panel web unificado (*Mi Panel*), sin requerir conocimientos técnicos ni acceso a la consola interna de Django.

### 1.2. Arquitectura tecnológica resumida

- **Backend:** Python con Django 5.2.
- **Interfaz de usuario:** HTML, JavaScript y Tailwind CSS 3 (diseño responsivo para computadoras, tablets y celulares).
- **Base de datos y archivos:** PostgreSQL y Supabase Storage (para fotos de perfil, imágenes de publicaciones, diplomas y documentos oficiales).
- **Despliegue en producción:** Render con servidor Gunicorn y archivos estáticos optimizados con WhiteNoise.

### 1.3. Requisitos de uso

- Cualquier navegador web moderno actualizado (Google Chrome, Microsoft Edge, Mozilla Firefox o Safari).
- Conexión a internet.
- Para funciones privadas: cuenta de usuario activa otorgada por la administración del Colegio.

### 1.4. Matriz de roles y permisos

El sistema cuenta con **acceso público abierto** y **tres roles autenticados** con permisos diferenciados:

| Funcionalidad / Módulo | Público (sin sesión) | Matriculado | Colaborador | Administrador |
| --- | :---: | :---: | :---: | :---: |
| Consultar portal institucional y noticias públicas | Sí | Sí | Sí | Sí |
| Consultar Directorio público y perfiles habilitados | Sí | Sí | Sí | Sí |
| Descargar documentos públicos (leyes, aranceles, modelos) | Sí | Sí | Sí | Sí |
| Ver contenidos y documentos exclusivos para *Matriculados* | No | Sí | Sí | Sí |
| Ver contenidos y documentos de uso *Interno* | No | No | Sí | Sí |
| Consultar y editar datos propios de contacto, foto y domicilio real | No | Sí | Sí | Sí |
| Configurar visibilidad pública de email y teléfono | No | Sí | Sí | Sí |
| Consultar datos propios de matrícula, títulos y estado | No | Sí | Sí *(si posee matrícula)* | Sí *(si posee matrícula)* |
| Crear, editar, publicar, programar y eliminar contenidos | No | No | Sí | Sí |
| Gestionar usuarios y asignar roles | No | No | No | Sí |
| Gestionar matriculados, títulos, estados y antecedentes | No | No | No | Sí |
| Gestionar especialidades y universidades | No | No | No | Sí |
| Gestionar Comisiones y Autoridades vigentes | No | No | No | Sí |
| Subir, editar, eliminar y controlar vigencia de documentos oficiales | No | No | No | Sí |

---

## 2. Portal Institucional y Directorio Público

> **Aplica a:** Público general y todos los roles. No requiere iniciar sesión.

### 2.1. Navegación principal y página de Inicio

Al ingresar a `https://colegiogeologoscatamarca.onrender.com/`, el usuario visualiza la **barra de navegación superior** organizada en cinco accesos principales (en celulares y tablets se agrupa en el botón **Menú**):

1. **Institucional** *(desplegable)*: *Quiénes somos*, *Autoridades* y *Documentos*.
2. **Noticias**: listado general de noticias, comunicados oficiales y eventos.
3. **Matriculación** *(desplegable)*: *Requisitos y Trámites* y *Directorio de Profesionales*.
4. **Profesionales** *(desplegable)*: *Servicios*, *Beneficios* y *Bolsa de Trabajo*.
5. **Capacitaciones**: cursos, talleres y jornadas profesionales.

En el extremo derecho de la barra se ubica el botón **Iniciar sesión** (o el acceso a **Mi Panel** y **Cerrar sesión** cuando el usuario ya ingresó).

La **Página de Inicio** presenta una síntesis dinámica del sitio:
- Portada institucional y métrica actualizada de matriculados registrados.
- Accesos directos por especialidad hacia el Directorio de Profesionales.
- Últimas noticias publicadas, próximas capacitaciones y documentos oficiales recientes.

> **[📸 CAPTURA — Página de Inicio (Vista Desktop)]**
<img width="1362" height="770" alt="CAPTURA 01" src="https://github.com/user-attachments/assets/56a117f4-c4b0-47a5-9bc2-4bd869cc4a7b" />

---

### 2.2. Sección Institucional

- **Quiénes somos:** información institucional, misión, visión y datos de contacto del Colegio.
- **Autoridades:** muestra automáticamente los integrantes **vigentes** de la **Comisión Directiva** (Presidente/a, Vicepresidente/a, Secretario/a, Tesorero/a y Vocales) y de la **Comisión Revisora de Cuentas**, ordenados jerárquicamente según los mandatos cargados por la administración.
- **Documentos:** repositorio oficial de leyes, estatutos, reglamentos, resoluciones, actas, convenios, aranceles y modelos. Permite:
  - Buscar por título, número oficial o descripción.
  - Filtrar por **Categoría** (*Ley*, *Estatuto*, *Reglamento*, *Resolución*, *Acta*, *Convenio*, *Arancel*, *Modelo*, *Otro*).
  - Filtrar por **Vigencia** (*Vigentes*, *No vigentes* o *Todos*).
  - Visualizar/descargar archivos en formato **PDF** o **Word (`.docx` / `.doc`)**.

> **[📸 CAPTURA — Autoridades Vigentes]**
<img width="1362" height="770" alt="CAPTURA 03a" src="https://github.com/user-attachments/assets/02053b79-31c7-4b29-a459-b25eb55a379d" />


> **[📸 CAPTURA — Repositorio de Documentos]**
<img width="1362" height="770" alt="CAPTURA 03b" src="https://github.com/user-attachments/assets/c558f4e6-27cf-45c9-9af7-3c8ef9f86542" />

---

### 2.3. Directorio de Profesionales y Trámites de Matriculación

- **Requisitos y Trámites:** guía del circuito administrativo de matriculación y renovación, junto con la descarga directa de **modelos de notas y formularios** vigentes.
- **Directorio de Profesionales:** padrón público de geólogos matriculados que cuenten con estado registral definido.

#### Cómo buscar un profesional

1. Ingresá a **Matriculación → Directorio de Profesionales**.
2. Escribí en el buscador un **nombre**, **apellido** o **número de matrícula**.
3. Opcionalmente, seleccioná una **Especialidad** en el menú desplegable.
4. Hacé clic en buscar/filtrar. Los resultados se muestran paginados de a 12 profesionales, distinguiendo visualmente el estado de matrícula:
   - **Activa:** profesional habilitado al día.
   - **Suspendida:** matrícula temporalmente inhabilitada.
   - **Baja:** matrícula dada de baja.
5. Hacé clic sobre un profesional para abrir su **Perfil Público**, donde se visualizan:
   - Nombre completo, número de matrícula, estado registral vigente y condición de jubilado (si corresponde).
   - Especialidades y títulos universitarios con universidad emisora.
   - Domicilio profesional (si fue registrado).
   - **Correo electrónico y teléfono:** *únicamente si el profesional autorizó expresamente su publicación* (Ley 25.326).

> **[📸 CAPTURA — Directorio Público de Profesionales]**
<img width="1362" height="770" alt="CAPTURA 04" src="https://github.com/user-attachments/assets/94e6ec5e-a0d5-444b-9323-8f5c387c4f66" />


> **[📸 CAPTURA — Perfil Público de un Matriculado]**
<img width="1362" height="770" alt="CAPTURA 05" src="https://github.com/user-attachments/assets/48381b73-05ea-4066-b4f8-011e6318d6a1" />

---

### 2.4. Noticias, Capacitaciones y Sección Profesionales

El sistema organiza las publicaciones automáticamente según su tipo en secciones dedicadas:

- **Noticias:** agrupa *Noticias*, *Comunicados Oficiales*, *Eventos* y *Otros*, con buscador de texto y filtro por tipo. Al abrir una publicación, muestra imagen de portada, galería de fotos, cuerpo formateado, publicaciones relacionadas del mismo tipo y un botón inteligente para volver a la sección desde la que se ingresó.
- **Capacitaciones:** lista cursos, talleres y jornadas, indicando fecha/hora de inicio y fin, modalidad (*Presencial*, *Virtual* o *Híbrida*), lugar o plataforma, cupo máximo y botón de **enlace de inscripción externo**.
- **Profesionales → Servicios:** información sobre constancias, visados técnicos y listado automático de **tablas de aranceles vigentes** en PDF.
- **Profesionales → Beneficios:** convenios, descuentos y acuerdos vigentes para matriculados, con buscador.
- **Profesionales → Bolsa de Trabajo:** convocatorias y búsquedas laborales del sector geológico, con buscador.

> **[📸 CAPTURA — Noticias, Capacitaciones y Detalle de Publicación]**
<img width="1362" height="770" alt="CAPTURA 06" src="https://github.com/user-attachments/assets/b3c2b7fe-7a94-48de-8297-995aa51ac9e4" />

---

## 3. Acceso al Sistema y Seguridad de la Cuenta

> **Aplica a:** Matriculados, Colaboradores y Administradores.

### 3.1. Iniciar sesión

1. Hacé clic en **Iniciar sesión** en la esquina superior derecha.
2. Ingresá tu **Nombre de usuario** y **Contraseña** entregados por la administración del Colegio.
3. Hacé clic en **Ingresar**.

> **Regla de seguridad por estado de matrícula:** si un matriculado tiene su matrícula en estado **Baja** o con una **Suspensión vigente**, el sistema impide el inicio de sesión y muestra el motivo exacto (y la fecha de finalización, si la suspensión es temporal). Al concluir una suspensión temporal, el acceso se restablece automáticamente.

> **[📸 CAPTURA — Pantalla de Inicio de Sesión]**
<img width="1362" height="770" alt="CAPTURA 07" src="https://github.com/user-attachments/assets/7740e6b2-0589-4bc6-acfa-219e2cdb3a70" />

### 3.2. Cambio obligatorio de contraseña en el primer ingreso

Por seguridad, toda cuenta nueva creada por un Administrador nace con la marca de **cambio obligatorio de contraseña**.

1. Al iniciar sesión por primera vez, el sistema redirige automáticamente a **Cambiar contraseña**.
2. No podrás navegar por otras secciones hasta completar el cambio (solo permanecerá disponible *Cerrar sesión*).
3. Ingresá tu **contraseña actual** (inicial) y tu **nueva contraseña** (dos veces).
4. Al confirmar, quedarás habilitado para operar normalmente en el sistema.

> **[📸 CAPTURA — Cambio Obligatorio de Contraseña]**
<img width="1362" height="770" alt="CAPTURA 08" src="https://github.com/user-attachments/assets/1804f48f-2de7-40c6-8f92-e1480b50a3e5" />

### 3.3. Recuperar contraseña olvidada

1. En la pantalla de inicio de sesión, hacé clic en **¿Olvidaste tu contraseña?**.
2. Ingresá el **correo electrónico** registrado en tu cuenta y enviá la solicitud.
3. Revisá tu casilla de correo y abrí el enlace seguro de restablecimiento.
4. Definí una nueva contraseña y confirmá.

### 3.4. Cerrar sesión

Para finalizar tu sesión de forma segura (especialmente en equipos compartidos), hacé clic en **Cerrar sesión** en la barra superior. El sistema confirmará el cierre mediante una notificación en pantalla.

---

## 4. Guía del Matriculado

> **Rol:** Profesional registrado en el Colegio con matrícula asociada.
> **Acceso:** Barra superior → **Mi Panel**.

Al ingresar a **Mi Panel**, el Matriculado visualiza una barra horizontal con dos pestañas: **Mis datos** y **Mi matrícula**. Además, mientras tenga sesión iniciada, podrá ver automáticamente publicaciones y documentos marcados con visibilidad **Matriculados** en todo el portal.

### 4.1. Pestaña «Mis datos» (Perfil y Autogestión)

Esta pestaña se divide en información de **solo lectura** (resguardada por la administración) y un formulario de **autogestión**:

- **Datos de solo lectura:**
  - *Cuenta de acceso:* nombre de usuario, último ingreso y fecha de alta.
  - *Identidad personal (Ley 25.326):* nombre completo, DNI, CUIL/CUIT, fecha y lugar de nacimiento, nacionalidad. *(Si necesitás corregir alguno de estos datos legales, debés solicitarlo a la administración del Colegio).*
- **Datos que podés actualizar vos mismo:**
  - **Foto de perfil** (se almacena de forma segura en la nube).
  - **Correo electrónico** (obligatorio y único en el sistema) y **Teléfono** (formato argentino o internacional, ej. `+54 383 4123456`).
  - **Preferencias independientes de visibilidad pública:**
    - Casilla **Publicar email**: decide si tu correo aparece en tu perfil del Directorio público.
    - Casilla **Publicar teléfono**: decide si tu teléfono aparece en tu perfil del Directorio público.
    - *Por defecto, ambas opciones nacen desmarcadas para proteger tu privacidad.*
  - **Domicilio real:** calle, número, piso/depto, localidad, provincia, país y código postal.
- **Cambio de contraseña:** botón **Modificar contraseña** en el encabezado de la tarjeta para cambiar tu clave en cualquier momento.

Al finalizar los cambios, hacé clic en **Guardar cambios**. El sistema confirmará la actualización con un mensaje de éxito.

> **[📸 CAPTURA — Panel del Matriculado: Pestaña «Mis datos»]**
<img width="1362" height="770" alt="CAPTURA 09" src="https://github.com/user-attachments/assets/9032416c-67cf-4714-9315-fe035813899f" />

### 4.2. Pestaña «Mi matrícula»

Permite consultar en cualquier momento tu situación registral oficial:
- Número de matrícula, fecha de matriculación, libro y folio.
- **Estado actual de matrícula** (*Activa*, *Suspendida* o *Baja*) y fechas de vigencia.
- Especialidades asociadas y condición de jubilado.
- **Títulos universitarios** registrados (denominación, nivel, universidad emisora y fechas).

> **[📸 CAPTURA — Panel del Matriculado: Pestaña «Mi matrícula»]**
<img width="1362" height="770" alt="CAPTURA 10" src="https://github.com/user-attachments/assets/bce0e18b-dc1b-4c2a-a7eb-701b3239a922" />

---

## 5. Guía del Colaborador

> **Rol:** Usuario autorizado para prensa, difusión y gestión de contenidos institucionales.
> **Acceso:** Barra superior → **Mi Panel** → pestaña **Contenidos**.

El Colaborador posee acceso a **Mis datos** (y **Mi matrícula** si también es geólogo matriculado) y a la pestaña **Contenidos**. No tiene acceso a administración de usuarios, padrón de matriculados, comisiones ni documentos oficiales.

### 5.1. Listado y gestión de contenidos

En la pestaña **Contenidos** podés:
- Buscar publicaciones por título o resumen.
- Filtrar por **Tipo de contenido**.
- Ver el estado actual de cada publicación (*Borrador*, *Programado*, *Publicado* o *Archivado*) y su nivel de visibilidad.
- Ejecutar acciones rápidas por fila: **Editar**, **Pausar / Publicar** con un clic (alterna entre *Borrador* y *Publicado* inmediato) o **Eliminar**.

> **[📸 CAPTURA — Panel del Colaborador: Gestión de Contenidos]**
<img width="1362" height="770" alt="CAPTURA 11" src="https://github.com/user-attachments/assets/74416834-e5e1-43f6-8ff8-5d5f983fed76" />

### 5.2. Crear o editar una publicación

Hacé clic en **Nuevo contenido** y completá los siguientes bloques:

1. **Clasificación y destino automático:**
   - **Tipo de contenido:** define en qué sección del portal aparecerá automáticamente:
     - *Noticia*, *Comunicado Oficial*, *Evento* u *Otro* → se muestran en **Noticias**.
     - *Capacitación* → se muestra en **Capacitaciones**.
     - *Beneficio* → se muestra en **Profesionales → Beneficios**.
     - *Convocatoria Laboral* → se muestra en **Profesionales → Bolsa de Trabajo**.
   - **Visibilidad:**
     - *Público:* visible para cualquier visitante.
     - *Matriculados:* visible solo para usuarios con sesión iniciada.
     - *Interno:* visible solo para Colaboradores y Administradores.
2. **Redacción:**
   - **Título** (obligatorio, mínimo 3 caracteres; genera automáticamente el enlace amigable de la publicación).
   - **Resumen** (opcional, aparece en tarjetas y listados).
   - **Cuerpo** (editor de texto enriquecido; opcional si la publicación es un flyer o afiche gráfico).
3. **Detalles de Evento / Capacitación** *(se despliega automáticamente al elegir tipo «Evento» o «Capacitación»)*:
   - Fecha y hora de **inicio** *(obligatorio)* y **finalización** *(opcional, no puede ser anterior al inicio)*.
   - **Modalidad:** *Presencial*, *Virtual* o *Híbrida* *(obligatorio)*.
   - **Lugar o plataforma** *(obligatorio)*.
   - **Cupo máximo** *(opcional)* y **Enlace de inscripción** externo *(opcional, URL válida)*.
4. **Imágenes y galería:**
   - **Imagen de portada** (JPG, PNG o WEBP) y **Epígrafe / Pie de foto**. Si no se sube portada, el sistema asigna automáticamente una imagen institucional por defecto.
   - **Imágenes adicionales (Galería):** permite seleccionar múltiples fotos en simultáneo; al editar, cada foto puede eliminarse individualmente.
5. **Publicación (sin aprobación previa):**
   - **Publicación inmediata:** publica al instante con la fecha y hora actual del servidor.
   - **Programada:** ingresando una fecha y hora futura, el contenido queda en estado *Programado* y se vuelve visible automáticamente al llegar esa fecha.
   - **Borrador:** dejando vacía la fecha de publicación, el contenido se guarda sin mostrarse al público.

> **[📸 CAPTURA — Formulario de Creación/Edición de Contenido]**
<img width="1362" height="770" alt="CAPTURA 12" src="https://github.com/user-attachments/assets/ed15bb01-702a-4d6d-945f-4f4075bb93f8" />

---

## 6. Guía del Administrador

> **Rol:** Usuario con control integral del sistema desde la interfaz web.
> **Acceso:** Barra superior → **Mi Panel**.

El Administrador dispone de las **9 pestañas completas** en **Mi Panel**: *Mis datos*, *Mi matrícula* (si corresponde), *Contenidos*, *Usuarios*, *Comisiones*, *Matriculados*, *Especialidades*, *Universidades* y *Documentos*.

> **[📸 CAPTURA — Panel del Administrador: Vista General de Pestañas]**
<img width="1362" height="770" alt="CAPTURA 13" src="https://github.com/user-attachments/assets/73c0b135-d8cf-404d-9bb2-86292f63711b" />

---

### 6.1. Gestión de Usuarios (Pestaña «Usuarios»)

Permite administrar las cuentas de acceso al sistema:

- **Crear nuevo usuario:**
  - *Campos obligatorios:* nombre de usuario, correo electrónico, contraseña inicial (mínimo 8 caracteres), nombre, apellido y DNI.
  - *Campos opcionales:* CUIL/CUIT (el sistema valida coherencia matemática con el DNI), fecha de nacimiento (mayores de 18 años), lugar de nacimiento, nacionalidad, teléfono, foto de perfil y domicilio real.
  - *Rol / Grupo especial:* seleccioná **Administradores** o **Colaboradores** únicamente si el usuario cumplirá funciones de gestión. Si será un profesional matriculado, dejalo en *Sin grupo especial* — el rol **Matriculados** se asigna automáticamente al crear su matrícula.
  - *Seguridad automática:* toda cuenta nueva obliga a cambiar la contraseña en el primer ingreso y nace con visibilidad de email y teléfono en privado.
- **Editar usuario:**
  - Permite corregir datos legales, cambiar el grupo/rol, **activar o desactivar** la cuenta, forzar cambio de contraseña o asignar manualmente una **nueva contraseña** en caso de requerirlo.

> **[📸 CAPTURA — Alta / Edición de Usuario]**
<img width="1362" height="770" alt="CAPTURA 14" src="https://github.com/user-attachments/assets/432789e9-2190-4ea5-b011-8d8eafe54d1e" />

---

### 6.2. Gestión de Matriculados y Legajo Profesional (Pestaña «Matriculados»)

#### A. Listado y búsqueda
En la pestaña **Matriculados** podés buscar por número de matrícula, nombre, apellido, DNI o correo electrónico, y filtrar por especialidad.

#### B. Registrar un nuevo Matriculado
1. Seleccioná el **Usuario** previamente creado.
2. Ingresá **Número de matrícula** (obligatorio y único), **Fecha de matriculación**, **Libro**, **Folio**, condición de **Jubilado**, **Especialidades** y **Domicilio profesional**.
   - *Atajo productivo:* si una **Especialidad** o **Universidad** aún no existe en el catálogo, podés crearla en el momento mediante el botón rápido de ventana emergente sin perder los datos cargados en el formulario.
3. Opcionalmente, cargá en el mismo paso el **Título universitario habilitante** (denominación, nivel *Pregrado/Grado/Posgrado*, universidad emisora, fechas y escaneo del diploma).
4. Al guardar, el sistema ejecuta automáticamente y en un solo paso:
   - Crea la matrícula y el título (si se cargó).
   - Genera el primer registro de estado en **ACTIVA** con una vigencia inicial de **12 meses** (si se indicó fecha de matriculación).
   - Asigna automáticamente al usuario el grupo **Matriculados**.

#### C. Ficha Completa del Matriculado
Desde el listado de matriculados, abrí la ficha de cualquier profesional para gestionar sus cuatro secciones:

1. **Datos profesionales y domicilio profesional:** botón *Editar* para actualizar libro, folio, especialidades, condición de jubilado o domicilio profesional.
2. **Títulos universitarios:** agregar nuevos títulos o editar existentes (con validación cronológica: la expedición no puede ser anterior al egreso) y adjuntar escaneo del diploma.
3. **Historial de estados de matrícula:**
   - Permite registrar cambios de estado: **Activa**, **Suspendida** o **Baja**, indicando fecha de inicio, fecha de finalización (vigencia en *Activa* o fin de sanción en *Suspendida*), motivo obligatorio, número de resolución/acta y, opcionalmente, vinculación a un antecedente disciplinario.
   - **Control automático de vigencia:** si una matrícula en estado *Activa* supera su fecha de vencimiento, el sistema registra automáticamente una transición auditable a **Suspendida** por *"Período de vigencia finalizado"*, reflejándola en el Directorio y bloqueando el inicio de sesión hasta su renovación.
4. **Antecedentes disciplinarios:**
   - Permite registrar y editar expedientes disciplinarios con número de expediente único, fecha de firmeza, descripción y tipo de sanción (*Apercibimiento*, *Amonestación*, *Multa* con monto obligatorio, *Suspensión* con fechas de inicio/fin, o *Cancelación*).

> **[📸 CAPTURA — Ficha Completa del Matriculado]**
<img width="1362" height="770" alt="CAPTURA 15" src="https://github.com/user-attachments/assets/c9521941-ed7d-42aa-92dd-583042adf13e" />

---

### 6.3. Catálogos Maestros: Especialidades y Universidades

- **Pestaña «Especialidades»:** buscar, agregar y editar especialidades geológicas (nombre y descripción).
- **Pestaña «Universidades»:** buscar, agregar y editar universidades emisoras de títulos (nombre, sigla y país).

Mantener estos catálogos normalizados garantiza filtros limpios en el Directorio Público y consistencia en los títulos cargados.

---

### 6.4. Gestión de Comisiones y Autoridades (Pestaña «Comisiones»)

Permite administrar los mandatos de las autoridades del Colegio, con impacto directo en la sección pública **Institucional → Autoridades**:

1. Filtrá por **Comisión** (*Comisión Directiva* o *Comisión Revisora de Cuentas*) y por **Estado** (*Vigente* o *Concluido*).
2. Hacé clic en **Asignar cargo**, elegí el usuario activo, la comisión, el cargo correspondiente (el sistema valida que el cargo pertenezca a la comisión elegida) y las fechas de asunción y finalización de mandato.
3. Podés **Editar** un mandato o utilizar la acción directa **Finalizar mandato**, que establece la fecha del día actual como cierre del cargo.

> **[📸 CAPTURA — Gestión de Comisiones y Autoridades]**
<img width="1362" height="770" alt="CAPTURA 16" src="https://github.com/user-attachments/assets/c9db217c-7e31-4d30-ac22-40eaefd5ab38" />

---

### 6.5. Gestión de Documentos Oficiales (Pestaña «Documentos»)

Permite subir y administrar el repositorio normativo e institucional:

1. Filtrá documentos existentes por **Categoría**, **Vigencia** o búsqueda libre (título, número oficial o descripción).
2. Hacé clic en **Nuevo documento** y completá:
   - **Título** *(obligatorio, mínimo 3 caracteres)* y **Número o identificación oficial** *(ej. `Ley Prov. N° 4118` o `Res. N° 05/2024`)*.
   - **Categoría:** *Ley*, *Estatuto*, *Reglamento*, *Resolución*, *Acta*, *Convenio*, *Arancel*, *Modelo* u *Otro*.
     - *Nota de integración automática:* los documentos vigentes de categoría **Arancel** aparecen automáticamente en *Profesionales → Servicios*, y los de categoría **Modelo** aparecen en *Matriculación → Requisitos y Trámites*.
   - **Fecha del documento** *(no puede ser futura)* y **Descripción**.
   - **Archivo:** formato **PDF (`.pdf`)** o **Word (`.docx`, `.doc`)**, tamaño máximo **10 MB**.
   - **Visibilidad:** *Público*, *Matriculados* o *Interno*.
   - **Vigente:** tildado si el documento está en vigor.
3. Desde la tabla del panel podés **Editar**, **Eliminar** o alternar rápidamente el estado **Vigente / No vigente** con un clic (conservando el archivo histórico sin borrarlo).

> **[📸 CAPTURA — Gestión de Documentos Oficiales]**
<img width="1362" height="770" alt="CAPTURA 17a" src="https://github.com/user-attachments/assets/bca7b1fe-7c31-4b60-8417-4d98776b3cb6" />


> **[📸 CAPTURA — Agregar Nuevo Documento Oficial]**
<img width="1362" height="770" alt="CAPTURA 17b" src="https://github.com/user-attachments/assets/2292f972-84df-4e92-a27b-32dbf71cab5f" />

### 6.6. Gestión de Contenidos

El Administrador cuenta exactamente con las mismas capacidades descritas en la [Sección 5 — Guía del Colaborador](#5-guía-del-colaborador) para crear, editar, programar, pausar y eliminar publicaciones.

---

## 7. Preguntas Frecuentes y Resolución de Problemas

| Situación / Problema | Causa probable | Solución |
| --- | --- | --- |
| **No puedo iniciar sesión aunque mi contraseña es correcta.** | Tu matrícula se encuentra en estado *Suspendida* (o venció su período de vigencia) o *Baja*, o tu cuenta está inactiva. | Revisá el mensaje que muestra la pantalla de acceso y comunicate con la administración del Colegio para regularizar tu estado. |
| **Al entrar por primera vez me lleva siempre a cambiar la contraseña.** | Es una medida de seguridad obligatoria para cuentas nuevas. | Definí tu nueva contraseña personal y confirmá; luego podrás navegar normalmente. |
| **Mi correo o teléfono no aparece en el Directorio Público.** | Por la Ley 25.326, ambos datos nacen ocultos por defecto. | Ingresá a **Mi Panel → Mis datos**, marcá *Publicar email* y/o *Publicar teléfono* y guardá los cambios. |
| **Publiqué una noticia pero no aparece en el sitio público.** | Puede estar en estado *Borrador*, en estado *Programado* (fecha futura) o con visibilidad *Matriculados* / *Interno*. | Revisá la columna de estado y visibilidad en **Mi Panel → Contenidos** y usá la acción de publicar o editar visibilidad. |
| **Una capacitación no figura en la sección Noticias.** | Es el comportamiento esperado: cada tipo tiene su sección propia. | Buscala en la sección **Capacitaciones** del menú principal. Lo mismo aplica a *Beneficios* y *Bolsa de Trabajo*. |
| **El sistema rechaza el archivo al subir un documento oficial.** | El formato no es permitido o supera el límite de tamaño. | Verificá que el archivo sea `.pdf`, `.docx` o `.doc` y pese **10 MB o menos**. |
| **Un matriculado recién creado no aparece en el Directorio Público.** | El directorio solo muestra matriculados con al menos un estado registral definido. | Abrí su ficha en **Mi Panel → Matriculados** y verificá que tenga un registro en *Historial de estados de matrícula*. |

---
