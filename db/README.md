# /db · Base de datos de VEPO (Agua Inmaculada, sucursal Porfirio Díaz)

SGBD: **PostgreSQL 18**. Esquema: `agua_inmaculada`.

## Cómo ejecutar (en este orden)

1. Crear la base una sola vez (como `postgres`): `CREATE DATABASE vepo;`
2. Ejecutar los scripts sobre esa base:

```bash
psql -U postgres -d vepo -f db/01_ddl.sql         # estructura (borra y recrea el esquema)
psql -U postgres -d vepo -f db/02_dml.sql         # datos de prueba ficticios
psql -U postgres -d vepo -f db/03_consultas.sql   # consultas, vista y procedimiento
psql -U postgres -d vepo -f db/04_seguridad.sql   # usuarios con privilegios mínimos
```

Si el esquema ya tenía datos, `01_ddl.sql` los borra. Para volver a empezar, se repite desde el paso 1 del DDL.

## Qué hace cada archivo

| Archivo | Contenido |
|---|---|
| `01_ddl.sql` | 14 tablas con PK, FK, NOT NULL, UNIQUE, CHECK y reglas ON DELETE / ON UPDATE. Instala `pgcrypto` en `public`. |
| `02_dml.sql` | Datos ficticios: 12 empleados, 26 ventas, 11 entregas, 12 egresos, 12 capturas de calidad, 24 mediciones. Al final hay una consulta de verificación (12, 26, 11, 12, 12, 24). |
| `03_consultas.sql` | Q1 a Q10, vista `v_ventas_diarias`, procedimiento `sp_registrar_venta` y prueba de alta de empleado (CU-04). Cada consulta trae su resultado esperado en un comentario. |
| `04_seguridad.sql` | Roles `app_vepo` (SELECT/INSERT/UPDATE) y `respaldo_vepo` (solo lectura), pruebas de permisos y comandos de respaldo. |

## Datos de prueba

- Todas las cuentas usan la contraseña `Prueba#2026`, guardada como hash bcrypt. Usuarios: `responsable1`, `empleado2` … `empleado9`, `responsable11`.
- `empleado5` está inactivo; los empleados 10 y 12 no tienen cuenta; el 7 no tiene ventas; el 8 no tiene capturas de calidad.

## Antes de usar en la sucursal

- Cambiar las contraseñas `CAMBIAR_...` de `04_seguridad.sql`.
- Guardar las credenciales de `app_vepo` en un archivo `.env` que **no** se suba a Git.
- La aplicación se conecta como `app_vepo`, nunca como `postgres`.
