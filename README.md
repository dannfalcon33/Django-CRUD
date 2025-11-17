# Django App - Agenda de Contactos

![Captura de la app](capture/main.png)

Esta es una pequeña aplicación Django para gestionar una agenda de contactos (CRUD completo) con una interfaz moderna en una sola pantalla.

## Tecnologías utilizadas
- Django (backend y templates)
- SQLite (base de datos por defecto)
- HTML + CSS puro (`app/static/app/styles.css`)
- JavaScript con manejo de DOM y `fetch` para peticiones AJAX

## Características principales
- Listado de contactos en una tabla principal.
- Crear, editar y eliminar contactos sin recargar la página.
- Modal para crear/editar contactos con animación **fade‑in** desde arriba y fondo negro opaco.
- Confirmación de borrado mediante un modal dedicado (sin `alert` del navegador).
- Notificaciones tipo *toast* en la esquina superior derecha:
  - Verde al registrar un contacto.
  - Naranja al actualizar.
  - Roja al eliminar.

## Estructura relevante
- `manage.py` – script principal de administración de Django.
- `app/` – aplicación principal.
  - `models.py` – modelo `Contact` (definición de los campos del contacto).
  - `forms.py` – formulario de Django para el contacto.
  - `views.py` – vistas para listar, crear, actualizar y eliminar contactos (endpoints usados por `fetch`).
  - `urls.py` – rutas de la app (`index`, `contact_create`, `contact_update`, `contact_delete`).
  - `templates/app/base.html` – layout base (HTML común, `<head>`, nav, etc.).
  - `templates/app/index.html` – vista principal con la tabla, modales y JS de DOM.
  - `static/app/styles.css` – estilos globales, tabla, botones, modales y notificaciones.

## Cómo funciona el frontend

1. **Listado inicial**
   - La vista `index` renderiza `templates/app/index.html` con la lista de contactos (`contacts`).
   - Cada contacto se muestra en una fila de la tabla con botones **Editar** y **Eliminar**.

2. **Nuevo contacto**
   - El botón **“+ Nuevo contacto”** abre el modal `#contactModal` mediante DOM JS (`openModal("Nuevo contacto")`).
   - Al enviar el formulario, se toma la URL de creación desde `data-create-url` y se envía un `FormData` por `fetch` (POST con CSRF).
   - La respuesta JSON incluye el contacto creado; el JS construye una nueva fila con `buildRow(contact)` y la agrega al `<tbody>`.
   - Se muestra una notificación verde: *“Contacto registrado correctamente.”* y se cierra el modal.

3. **Editar contacto**
   - Al hacer clic en **Editar**, el script:
     - Rellena el formulario con los datos de la fila seleccionada (`fillForm(row)`).
     - Cambia el texto del botón a **“Actualizar contacto”**.
   - Al enviar el formulario:
     - Se detecta el `contact_id` y se utiliza la plantilla `data-update-url-template` para construir la URL del endpoint de actualización.
     - Se envía un `FormData` por `fetch`.
     - Si la respuesta es correcta, se actualiza la fila existente con `setRowValues(row, contact)`.
     - Se muestra una notificación naranja: *“Contacto actualizado correctamente.”* y se cierra el modal.

4. **Eliminar contacto**
   - Al hacer clic en **Eliminar**, ya no se usa `confirm()` del navegador.
   - En su lugar, se abre el modal `#confirmDeleteModal` mostrando el nombre del contacto:
     - El JS guarda la fila e ID en variables (`pendingDeleteRow`, `pendingDeleteId`).
     - El texto del modal se personaliza: `¿Eliminar el contacto "Nombre"?`.
   - Al confirmar eliminación:
     - Se envía una petición `fetch` al endpoint de borrado usando `data-delete-url-template`.
     - Si la eliminación es correcta, se remueve la fila de la tabla y, si no quedan contactos, se muestra una fila de estado vacío.
     - Se muestra una notificación roja: *“Contacto eliminado correctamente.”*.
   - Al cancelar o hacer clic fuera del diálogo, el modal de confirmación se cierra sin cambios.

## Cómo ejecutar el proyecto

1. Crear y activar un entorno virtual (opcional pero recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

2. Instalar dependencias (si tienes `requirements.txt`):
   ```bash
   pip install -r requirements.txt
   ```

3. Ejecutar migraciones:
   ```bash
   python manage.py migrate
   ```

4. Iniciar el servidor de desarrollo:
   ```bash
   python manage.py runserver
   ```

5. Abrir en el navegador:
   - Ir a `http://127.0.0.1:8000/` (o la URL que indique Django).

## Personalización rápida
- Cambiar estilos de colores, fuentes y fondos en `static/app/styles.css` (por ejemplo, variables CSS en `:root`).
- Ajustar textos y layout en `templates/app/index.html`.
- Extender el modelo de contacto (más campos) en `models.py` y actualizar formularios y plantillas en consecuencia.

