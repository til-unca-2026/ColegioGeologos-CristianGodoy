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

> **[📸 CAPTURA 01 — Página de Inicio (Vista Desktop)]**
> - **URL:** `/` (sin iniciar sesión).
> - **Qué debe verse:** Encabezado con logo y menú principal, portada institucional, bloques de últimas noticias/capacitaciones/documentos y acceso al botón de inicio de sesión.
> - **Sugerencia de encuadre:** Captura de pantalla completa (1920×1080 o scroll completo) para mostrar la identidad visual del producto final.

> **[📸 CAPTURA 02 — Diseño Responsivo (Vista Móvil)]**
> - **URL:** `/` (en resolución móvil, ej. 390×844 desde DevTools o celular).
> - **Qué debe verse:** Menú hamburguesa desplegado y tarjetas adaptadas a una sola columna.

---

### 2.2. Sección Institucional

- **Quiénes somos:** información institucional, misión, visión y datos de contacto del Colegio.
- **Autoridades:** muestra automáticamente los integrantes **vigentes** de la **Comisión Directiva** (Presidente/a, Vicepresidente/a, Secretario/a, Tesorero/a y Vocales) y de la **Comisión Revisora de Cuentas**, ordenados jerárquicamente según los mandatos cargados por la administración.
- **Documentos:** repositorio oficial de leyes, estatutos, reglamentos, resoluciones, actas, convenios, aranceles y modelos. Permite:
  - Buscar por título, número oficial o descripción.
  - Filtrar por **Categoría** (*Ley*, *Estatuto*, *Reglamento*, *Resolución*, *Acta*, *Convenio*, *Arancel*, *Modelo*, *Otro*).
  - Filtrar por **Vigencia** (*Vigentes*, *No vigentes* o *Todos*).
  - Visualizar/descargar archivos en formato **PDF** o **Word (`.docx` / `.doc`)**.

> **[📸 CAPTURA 03 — Autoridades Vigentes y Repositorio de Documentos]**
> - **URL:** `/accounts/autoridades/` y `/documents/`.
> - **Qué debe verse:** Tarjetas de Comisión Directiva / Revisora de Cuentas (Captura 03a) y listado de documentos con barra de filtros por categoría y vigencia (Captura 03b).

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

> **[📸 CAPTURA 04 — Directorio Público de Profesionales]**
> - **URL:** `/directory/`.
> - **Qué debe verse:** Barra de búsqueda, filtro por especialidad, tarjetas de matriculados mostrando claramente los distintivos de estado (*Activa* / *Suspendida* / *Baja*).

> **[📸 CAPTURA 05 — Perfil Público de un Matriculado]**
> - **URL:** `/directory/profesional/<id>/`.
> - **Qué debe verse:** Datos profesionales, títulos, especialidades, estado registral y cómo se respetan los datos de contacto según autorización del profesional.

---

### 2.4. Noticias, Capacitaciones y Sección Profesionales

El sistema organiza las publicaciones automáticamente según su tipo en secciones dedicadas:

- **Noticias:** agrupa *Noticias*, *Comunicados Oficiales*, *Eventos* y *Otros*, con buscador de texto y filtro por tipo. Al abrir una publicación, muestra imagen de portada, galería de fotos, cuerpo formateado, publicaciones relacionadas del mismo tipo y un botón inteligente para volver a la sección desde la que se ingresó.
- **Capacitaciones:** lista cursos, talleres y jornadas, indicando fecha/hora de inicio y fin, modalidad (*Presencial*, *Virtual* o *Híbrida*), lugar o plataforma, cupo máximo y botón de **enlace de inscripción externo**.
- **Profesionales → Servicios:** información sobre constancias, visados técnicos y listado automático de **tablas de aranceles vigentes** en PDF.
- **Profesionales → Beneficios:** convenios, descuentos y acuerdos vigentes para matriculados, con buscador.
- **Profesionales → Bolsa de Trabajo:** convocatorias y búsquedas laborales del sector geológico, con buscador.

> **[📸 CAPTURA 06 — Noticias, Capacitaciones y Detalle de Publicación]**
> - **URL:** `/content/`, `/content/capacitaciones/` y `/content/detalle/<slug>/`.
> - **Qué debe verse:** Listado con filtros, tarjeta de capacitación con modalidad/enlace de inscripción y vista de detalle con galería.

---

## 3. Acceso al Sistema y Seguridad de la Cuenta

> **Aplica a:** Matriculados, Colaboradores y Administradores.

### 3.1. Iniciar sesión

1. Hacé clic en **Iniciar sesión** en la esquina superior derecha.
2. Ingresá tu **Nombre de usuario** y **Contraseña** entregados por la administración del Colegio.
3. Hacé clic en **Ingresar**.

> **Regla de seguridad por estado de matrícula:** si un matriculado tiene su matrícula en estado **Baja** o con una **Suspensión vigente**, el sistema impide el inicio de sesión y muestra el motivo exacto (y la fecha de finalización, si la suspensión es temporal). Al concluir una suspensión temporal, el acceso se restablece automáticamente.

> **[📸 CAPTURA 07 — Pantalla de Inicio de Sesión]**
> - **URL:** `/accounts/login/`.
> - **Qué debe verse:** Formulario de usuario y contraseña, enlace de recuperación de contraseña y diseño institucional.

### 3.2. Cambio obligatorio de contraseña en el primer ingreso

Por seguridad, toda cuenta nueva creada por un Administrador nace con la marca de **cambio obligatorio de contraseña**.

1. Al iniciar sesión por primera vez, el sistema redirige automáticamente a **Cambiar contraseña**.
2. No podrás navegar por otras secciones hasta completar el cambio (solo permanecerá disponible *Cerrar sesión*).
3. Ingresá tu **contraseña actual** (inicial) y tu **nueva contraseña** (dos veces).
4. Al confirmar, quedarás habilitado para operar normalmente en el sistema.

> **[📸 CAPTURA 08 — Cambio Obligatorio de Contraseña]**
> - **URL:** `/accounts/password/change/`.
> - **Qué debe verse:** Formulario de contraseña actual, nueva contraseña y confirmación.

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

> **[📸 CAPTURA 09 — Panel del Matriculado: Pestaña «Mis datos»]**
> - **URL:** `/accounts/dashboard/?tab=perfil` (sesión de Matriculado).
> - **Qué debe verse:** Barra de pestañas mostrando únicamente *Mis datos* y *Mi matrícula*, bloque de identidad de solo lectura, botón *Modificar contraseña*, casillas de visibilidad pública y formulario de contacto/domicilio.

### 4.2. Pestaña «Mi matrícula»

Permite consultar en cualquier momento tu situación registral oficial:
- Número de matrícula, fecha de matriculación, libro y folio.
- **Estado actual de matrícula** (*Activa*, *Suspendida* o *Baja*) y fechas de vigencia.
- Especialidades asociadas y condición de jubilado.
- **Títulos universitarios** registrados (denominación, nivel, universidad emisora y fechas).

> **[📸 CAPTURA 10 — Panel del Matriculado: Pestaña «Mi matrícula»]**
> - **URL:** `/accounts/dashboard/?tab=matricula` (sesión de Matriculado).
> - **Qué debe verse:** Estado vigente de la matrícula, datos de libro/folio, especialidades y listado de títulos registrados.

> **[🎥 VIDEO TUTORIAL OPCIONAL 01 — Recorrido del Matriculado (1–2 min)]**
> *Sugerencia de guion:* Iniciar sesión → cambiar contraseña inicial → actualizar teléfono y activar "Publicar email" → verificar el cambio en el Directorio Público → consultar pestaña *Mi matrícula*.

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

> **[📸 CAPTURA 11 — Panel del Colaborador: Gestión de Contenidos]**
> - **URL:** `/accounts/dashboard/?tab=contenidos` (sesión de Colaborador).
> - **Qué debe verse:** Barra de pestañas acotada al rol Colaborador, buscador/filtro por tipo, botón *Nuevo contenido* y tabla con estados y botones de acción.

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

> **[📸 CAPTURA 12 — Formulario de Creación/Edición de Contenido]**
> - **URL:** `/content/create/` (con tipo *Capacitación* o *Evento* seleccionado para mostrar los campos condicionales).
> - **Qué debe verse:** Selector de tipo y visibilidad, editor de cuerpo, bloque de detalles de evento, carga de portada/galería y opciones de publicación.

> **[🎥 VIDEO TUTORIAL OPCIONAL 02 — Publicación de Contenidos y Capacitaciones (2 min)]**
> *Sugerencia de guion:* Crear una capacitación con portada, fecha, modalidad y enlace de inscripción → publicar de inmediato → verificar cómo aparece en la sección **Capacitaciones** y pausar/reactivar desde el panel.

---

## 6. Guía del Administrador

> **Rol:** Usuario con control integral del sistema desde la interfaz web.
> **Acceso:** Barra superior → **Mi Panel**.

El Administrador dispone de las **9 pestañas completas** en **Mi Panel**: *Mis datos*, *Mi matrícula* (si corresponde), *Contenidos*, *Usuarios*, *Comisiones*, *Matriculados*, *Especialidades*, *Universidades* y *Documentos*.

> **[📸 CAPTURA 13 — Panel del Administrador: Vista General de Pestañas]**
> - **URL:** `/accounts/dashboard/?tab=admin_usuarios` (sesión de Administrador).
> - **Qué debe verse:** Barra superior del panel mostrando todas las pestañas administrativas disponibles.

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

> **[📸 CAPTURA 14 — Alta / Edición de Usuario]**
> - **URL:** `/accounts/dashboard/users/create/`.
> - **Qué debe verse:** Bloques ordenados del formulario (credenciales, identidad, rol/grupo especial y domicilio).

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

> **[📸 CAPTURA 15 — Ficha Completa del Matriculado]**
> - **URL:** `/directory/matriculados/<id>/`.
> - **Qué debe verse:** Resumen del matriculado, sección de Títulos universitarios, tabla de Historial de estados de matrícula y bloque de Antecedentes disciplinarios.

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

> **[📸 CAPTURA 16 — Gestión de Comisiones y Autoridades]**
> - **URL:** `/accounts/dashboard/?tab=admin_comision`.
> - **Qué debe verse:** Listado de autoridades con filtros de comisión/estado y botones de *Asignar cargo*, *Editar* y *Finalizar*.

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

> **[📸 CAPTURA 17 — Gestión de Documentos Oficiales]**
> - **URL:** `/accounts/dashboard/?tab=admin_documentos` y `/documents/create/`.
> - **Qué debe verse:** Tabla de documentos con filtros y estado de vigencia (Captura 17a) y formulario de carga con selector de categoría/visibilidad (Captura 17b).

### 6.6. Gestión de Contenidos

El Administrador cuenta exactamente con las mismas capacidades descritas en la [Sección 5 — Guía del Colaborador](#5-guía-del-colaborador) para crear, editar, programar, pausar y eliminar publicaciones.

> **[🎥 VIDEO TUTORIAL OPCIONAL 03 — Administración Integral del Colegio (3 min)]**
> *Sugerencia de guion:* Crear un usuario → registrarlo como matriculado con título → renovar/modificar su estado de matrícula → subir un documento de categoría *Arancel* y verificar que aparezca en *Servicios Profesionales*.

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

## Anexo: Checklist de Capturas de Pantalla y Plan de Videos

Usá esta lista de verificación para completar el material visual antes de exportar el documento final (PDF / Word / presentación).

### Capturas de pantalla recomendadas

| ID | Sección | Pantalla / URL | Rol de sesión | Estado |
| :---: | --- | --- | --- | :---: |
| **CAP-01** | 2.1 | Página de Inicio — Vista Desktop (`/`) | Público | [ ] |
| **CAP-02** | 2.1 | Página de Inicio — Vista Móvil (`/`) | Público | [ ] |
| **CAP-03** | 2.2 | Autoridades (`/accounts/autoridades/`) y Documentos (`/documents/`) | Público | [ ] |
| **CAP-04** | 2.3 | Directorio Público de Profesionales (`/directory/`) | Público | [ ] |
| **CAP-05** | 2.3 | Perfil Público de un Matriculado (`/directory/profesional/<id>/`) | Público | [ ] |
| **CAP-06** | 2.4 | Noticias (`/content/`), Capacitaciones (`/content/capacitaciones/`) y Detalle | Público | [ ] |
| **CAP-07** | 3.1 | Inicio de Sesión (`/accounts/login/`) | Público | [ ] |
| **CAP-08** | 3.2 | Cambio Obligatorio de Contraseña (`/accounts/password/change/`) | Cualquier rol (1er ingreso) | [ ] |
| **CAP-09** | 4.1 | Mi Panel — Pestaña *Mis datos* (`/accounts/dashboard/?tab=perfil`) | Matriculado | [ ] |
| **CAP-10** | 4.2 | Mi Panel — Pestaña *Mi matrícula* (`/accounts/dashboard/?tab=matricula`) | Matriculado | [ ] |
| **CAP-11** | 5.1 | Mi Panel — Pestaña *Contenidos* (`/accounts/dashboard/?tab=contenidos`) | Colaborador | [ ] |
| **CAP-12** | 5.2 | Formulario de Contenido con bloque de Evento/Capacitación (`/content/create/`) | Colaborador | [ ] |
| **CAP-13** | 6 | Mi Panel — Vista general de las 9 pestañas (`/accounts/dashboard/`) | Administrador | [ ] |
| **CAP-14** | 6.1 | Alta/Edición de Usuario (`/accounts/dashboard/users/create/`) | Administrador | [ ] |
| **CAP-15** | 6.2 | Ficha Completa del Matriculado (`/directory/matriculados/<id>/`) | Administrador | [ ] |
| **CAP-16** | 6.4 | Gestión de Comisiones y Autoridades (`/accounts/dashboard/?tab=admin_comision`) | Administrador | [ ] |
| **CAP-17** | 6.5 | Gestión y Carga de Documentos (`/accounts/dashboard/?tab=admin_documentos`) | Administrador | [ ] |

### Plan opcional de micro-videos tutoriales

Si decidís sumar videos, lo más efectivo (y estándar en entregas modernas) es grabar **3 micro-videos cortos** (1 a 3 minutos cada uno, en 1080p sin audio innecesario o con voz clara, usando OBS Studio o Loom) y enlazarlos con un código QR o link en la sección de cada rol:

1. **Video 1 — Portal Público y Matriculado (1–2 min):** navegación general, búsqueda en el directorio, primer ingreso, cambio de contraseña y configuración de visibilidad en *Mis datos*.
2. **Video 2 — Colaborador (2 min):** creación y publicación de una capacitación con imagen y enlace de inscripción, y uso de estados *Borrador / Programado / Publicado*.
3. **Video 3 — Administrador (3 min):** flujo completo de alta de usuario → alta de matrícula con título → cambio de estado registral → carga de documento oficial.
