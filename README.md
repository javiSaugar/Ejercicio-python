# Gestión de coches en consola · Python + MySQL

Aplicación de consola en Python para gestionar un inventario de coches, con login de usuarios y persistencia en **CSV**, **ficheros binarios (pickle)** y **MySQL**.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)

## Funcionalidades

- Login, alta y baja de usuarios contra la base de datos.
- Lectura de coches desde `Coches.csv`.
- Conversión CSV → objetos serializados (`Coches.dat`) → base de datos.
- CRUD completo en MySQL: listar, crear, buscar, modificar y borrar por matrícula.
- Mensajes en color con `colorama`.

## Arquitectura

Separación en capas tipo **MVC + DAO**:

| Archivo | Rol |
|---|---|
| `Main.py` | Punto de entrada |
| `Controlador.py` | Login, menú y flujo de la app |
| `Vista.py` | Salida por consola |
| `Coche.py` | Modelo |
| `CocheDao.py`, `UsuarioDao.py` | Acceso a datos (CSV, pickle y MySQL) |
| `ConexionBD.py` | Conexión a MySQL |
| `Helpers.py` | Validación de entradas y mensajes |

## Ejecutarlo en local

Requisitos: Python 3 y un servidor MySQL con una base de datos `coches`.

```bash
pip install mysql-connector-python colorama
cd Javier_saugar_Phy
python Main.py
```

Ajusta usuario y contraseña de MySQL en `ConexionBD.py`.

## Autor

**Javier Saugar** · [LinkedIn](https://www.linkedin.com/in/javiersaugar12/) · [GitHub](https://github.com/javiSaugar)
