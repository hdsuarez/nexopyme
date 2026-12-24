
# NexoPyme

Sistema de gestión empresarial orientado a pequeñas empresas de servicios.

## Descripción

NexoPyme es un proyecto de desarrollo Full Stack que busca facilitar la administración de empresas de servicios mediante la gestión de clientes, proveedores, compras, inventario de materiales y órdenes de trabajo.

Este proyecto tiene fines educativos y de portafolio profesional.

## Tecnologías

### Backend
- Python 3.12
- Django 6.1
- Django REST Framework
- MySQL 8.4

### Herramientas
- Git y GitHub
- Visual Studio Code / Cursor

## Funcionalidades previstas

- Gestión de empresas.
- Registro y autenticación de usuarios.
- Gestión de clientes y proveedores.
- Control de inventario de materiales consumibles.
- Registro de compras.
- Gestión de órdenes de trabajo.
- Control de movimientos de inventario.
- Dashboard e informes.

## Estado actual

- [x] Configuración inicial de Django.
- [x] Configuración del entorno virtual.
- [x] Configuración de conexión con MySQL.
- [x] Creación de la aplicación companies.
- [x] Creación del modelo Company.
- [x] Primera migración de companies.
- [x] Práctica de operaciones CRUD mediante Django ORM.
- [ ] Desarrollo de autenticación de usuarios.
- [ ] Desarrollo de API REST.
- [ ] Desarrollo del frontend con React y Tailwind CSS.

## Ejecución del backend

1. Activar el entorno virtual:

   `venv\Scripts\activate`

2. Instalar dependencias:

   `pip install -r requirements.txt`

3. Ejecutar migraciones:

   `python manage.py migrate`

4. Iniciar el servidor:

   `python manage.py runserver`

## Proyecto educativo

NexoPyme se desarrolla progresivamente como proyecto de aprendizaje y portafolio, aplicando buenas prácticas de desarrollo, documentación, pruebas y control de versiones.
