# App Finanzas

Aplicación web de gestión financiera personal desarrollada con **React, Python, FastAPI y PostgreSQL**. Permite registrar y organizar ingresos y gastos, controlar presupuestos y consultar estadísticas para realizar un seguimiento de las finanzas personales.

Proyecto personal desarrollado como práctica de desarrollo web full-stack, con especial atención a la creación de API REST, persistencia de datos y separación entre frontend y backend.

## Funcionalidades

- **Gestión de movimientos:** registro, edición y eliminación de ingresos y gastos.
- **Categorización:** clasificación de movimientos mediante categorías.
- **Filtros:** consulta del histórico por mes, año y categoría.
- **Resumen financiero:** visualización mensual de ingresos, gastos y dinero disponible.
- **Presupuestos:** creación y gestión de límites mensuales de gasto por categoría.
- **Análisis de gastos:** desglose por categorías, identificación de la categoría con mayor gasto y cálculo del gasto medio.
- **Visualización de datos:** gráficos comparativos de ingresos y gastos a lo largo del año.
- **Validación de datos:** controles en frontend y backend para garantizar la integridad de la información.
- **Persistencia:** almacenamiento de información en PostgreSQL mediante SQLAlchemy.

## Tecnologías

| Área | Tecnologías |
|---|---|
| Frontend | React, JavaScript, CSS |
| Backend | Python, FastAPI |
| ORM | SQLAlchemy |
| Base de datos | PostgreSQL |
| Validación | Pydantic |
| Control de versiones | Git y GitHub |

## Arquitectura

El proyecto está organizado en dos partes principales:

- **Frontend:** interfaz de usuario desarrollada con React, responsable de la interacción y visualización de los datos.
- **Backend:** API REST desarrollada con FastAPI, encargada de la lógica de negocio, validaciones y operaciones sobre la base de datos.

La comunicación entre ambas partes se realiza mediante peticiones HTTP a los diferentes endpoints de la API.

## Instalación y configuración

### Requisitos previos

- Python 3.12 o compatible.
- Node.js y npm.
- PostgreSQL.

### 1. Clonar el repositorio

```bash
git clone https://github.com/maberla1993/finanzas-app.git
cd finanzas-app
```

### 2. Configurar el backend

Acceder a la carpeta del backend:

```bash
cd backend
```

Crear y activar un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

### 3. Configurar PostgreSQL

Crear una base de datos PostgreSQL llamada `finanzas` y un usuario con permisos sobre ella.

Crear el archivo `.env` dentro de la carpeta `backend` con la siguiente configuración:

```env
DATABASE_URL=postgresql+psycopg://finanzas_user:TU_CONTRASEÑA@localhost:5432/finanzas
```

Sustituir `TU_CONTRASEÑA` por la contraseña configurada para el usuario de PostgreSQL.

**Importante:** el archivo `.env` contiene información sensible y no debe subirse al repositorio.

### 4. Iniciar el backend

Desde la carpeta `backend`:

```bash
fastapi dev main.py
```

La API estará disponible en:

`http://127.0.0.1:8000`

La documentación interactiva de los endpoints se encuentra en:

`http://127.0.0.1:8000/docs`

### 5. Configurar el frontend

Abrir una segunda terminal y acceder a la carpeta `frontend`:

```bash
cd frontend
```

Instalar las dependencias:

```bash
npm install
```

Iniciar el servidor de desarrollo:

```bash
npm run dev
```

Vite mostrará en la terminal la dirección local desde la que se puede acceder a la aplicación.

## Base de datos

El proyecto utiliza PostgreSQL como sistema de gestión de bases de datos y SQLAlchemy para la interacción con las tablas.

La estructura de las tablas se genera mediante los modelos definidos en el backend.

La migración inicial de datos desde SQLite a PostgreSQL se realizó mediante un script específico (`migrar_datos.py`).

## Objetivo del proyecto

Este proyecto tiene como objetivo poner en práctica conocimientos de desarrollo web full-stack, trabajando con tecnologías actuales y conceptos como:

- Desarrollo de API REST.
- Operaciones CRUD.
- Modelado y persistencia de datos relacionales.
- Validación de información.
- Integración entre frontend y backend.
- Configuración de entornos de desarrollo.
- Control de versiones con Git.
