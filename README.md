# 🚀 API con FastAPI 
---
## 📝 Introducción
Este proyecto es una **interfaz de programación de aplicaciones (API)** desarrollada como paso inicial en el aprendizaje de arquitecturas de software modernas. Utiliza **FastAPI**, un framework de alto rendimiento diseñado para construir APIs de forma rápida y eficiente con Python. 

---

## 🧐 ¿Qué es una API?
Una **API** (*Application Programming Interface*) actúa como un intermediario que permite que dos aplicaciones se comuniquen entre sí. En este proyecto, la API sirve como el "mesero" que recibe las peticiones del usuario, consulta los datos y entrega una respuesta estructurada en formato **JSON**. 

---

## 📝 Descripción
Este proyecto es una **API RESTful** profesional desarrollada con **FastAPI** y **PostgreSQL**. Implementa un sistema de comercio electrónico base que permite gestionar la persistencia de datos reales mediante un **ORM (SQLAlchemy)** y validaciones estrictas con **Pydantic**.

---
## ✨ Características Principales
*   **Base de Datos Relacional**: Implementación de llaves foráneas (**Foreign Keys**) para vincular pedidos con usuarios.
*   **Arquitectura Modular**: Separación clara entre Modelos de DB, Schemas de validación y lógica de servidor.
*   **Seguridad**: Manejo de credenciales mediante variables de entorno (`.env`) e ignoradas por Git.
*   **Documentación Automática**: Interfaz interactiva disponible en Swagger UI.

---


## 🎯 Objetivos
*   Comprender el funcionamiento de las peticiones **HTTP** (GET, POST, PUT, DELETE).
*   Implementar una estructura de proyecto profesional y escalable.
*   Aprender el manejo de entornos virtuales y dependencias en Python.
*   Generar documentación automática e interactiva con **Swagger UI**.

---
# 🛠️ Desarrollo y Stack Tecnológico
Hasta el momento, el proyecto ha implementado una arquitectura profesional integrando las siguientes herramientas de **código abierto**:

### 1. Librerías y Dependencias
*   **FastAPI**: Framework principal para la construcción de la API de alto rendimiento.
*   **Uvicorn [standard]**: Servidor ASGI para la ejecución y despliegue del entorno de desarrollo.
*   **SQLAlchemy**: Implementación de un **ORM** (Object Relational Mapper) para gestionar la base de datos mediante clases de Python, evitando SQL puro y aumentando la seguridad.
*   **psycopg2-binary**: Driver oficial para la comunicación efectiva entre Python y PostgreSQL.
*   **python-dotenv**: Gestión de variables de entorno para separar la configuración del código fuente.

### 2. Base de Datos (PostgreSQL)
Se ha migrado de un almacenamiento volátil en memoria a una **base de datos relacional robusta (PostgreSQL)**, permitiendo:
*   **Persistencia Real**: Los datos se mantienen tras reiniciar el servidor.
*   **Relaciones Complejas**: Capacidad para escalar a modelos de datos vinculados.
*   **Seguridad de Datos**: Implementación de tipos de datos estrictos y validaciones desde el motor.

### 4. Estructura de Archivos (Arquitectura Modular)
El proyecto se ha organizado siguiendo el principio de **Separación de Responsabilidades**:
*   `app/main.py`: Punto de entrada y orquestación de rutas.
*   `app/database.py`: Lógica de conexión y configuración del motor SQLAlchemy.
*   `app/models.py`: Definición del esquema de tablas de la base de datos.

---

## 🛠️ Tecnologías Utilizadas
*   **Lenguaje:** Python 3.x
*   **Framework:** FastAPI (Open Source)
*   **Servidor ASGI:** Uvicorn
*   **Validación de Datos:** Pydantic
*   **FastAPI:** Framework de alto  rendimiento.
*   **Uvicorn:** Servidor ASGI de producción.
*   **SQLAlchemy:** El ORM líder para Python.
*   **psycopg2-binary:** Conector oficial de PostgreSQL.
*  **python-dotenv:** Gestión segura de variables de entorno.


---
## 📂 Estructura del Proyecto
La organización del código sigue las mejores prácticas para mantener la escalabilidad y el orden:
```
FastAPI Learning Project/
├── app/
│   ├── main.py          # Punto de entrada y Endpoints (Rutas)
│   ├── models.py        # Modelos de SQLAlchemy (Tablas de Postgres)
│   ├── schemas.py       # Schemas de Pydantic (Validación de Datos)
│   └── database.py      # Configuración y motor de conexión a la DB
├── .env                 # Credenciales sensibles (Privado)
├── .env.example         # Guía de configuración para colaboradores
├── .gitignore           # Exclusión de archivos basura y secretos
└── requirements.txt     # Dependencias del proyecto
``` 
---
## 🚀 Próximas Mejoras (Roadmap)

Este proyecto es una base sólida que planeo escalar con las siguientes implementaciones:

*   **🔒 Autenticación JWT (JSON Web Tokens)**: Implementar un sistema de login seguro para que solo los usuarios registrados puedan realizar pedidos o ver su historial.
*   **📸 Gestión de Imágenes**: Integrar una API para que los productos puedan tener fotografías reales almacenadas en la nube.
*   **🛒 Carrito de Compras Completo**: Crear una tabla intermedia `detalles_pedido` para permitir que un solo pedido contenga múltiples productos y cantidades.
*   **🧪 Pruebas Automatizadas**: Añadir un set de tests con **Pytest** para asegurar que la API no se rompa al añadir nuevas funciones.
*   **🐳 Dockerización**: Crear un contenedor Docker para que el despliegue de la API y la base de datos sea idéntico en cualquier computadora.