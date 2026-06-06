# Gestor de gastos personales en Python

Aplicacion de consola para registrar ingresos y gastos, calcular resumen financiero, analizar gastos por categoria y exportar movimientos a CSV.

Este proyecto esta pensado como parte de un portafolio para mostrar fundamentos de Python, organizacion de codigo, persistencia en archivos, pruebas automatizadas y uso de GitHub Actions.

## Funcionalidades

- Registrar ingresos.
- Registrar gastos.
- Ver todos los movimientos.
- Calcular ingresos, gastos y saldo.
- Agrupar gastos por categoria.
- Filtrar movimientos por mes.
- Exportar movimientos a CSV.
- Eliminar movimientos.
- Guardar datos localmente en JSON.

## Tecnologias usadas

- Python 3.12
- JSON para persistencia local
- CSV para exportacion
- Unittest para pruebas
- GitHub Actions para ejecutar tests automaticamente

## Estructura

```text
gestor-gastos-python/
├── expense_tracker/
│   ├── cli.py
│   ├── exporter.py
│   ├── models.py
│   ├── reports.py
│   └── storage.py
├── tests/
│   └── test_reports.py
├── .github/workflows/tests.yml
├── main.py
├── iniciar.bat
└── README.md
```

## Como ejecutar

Desde PowerShell:

```powershell
python .\main.py
```

Tambien puedes abrir:

```text
iniciar.bat
```

## Como usar

Al iniciar veras este menu:

```text
1. Ver movimientos
2. Agregar ingreso
3. Agregar gasto
4. Ver resumen
5. Ver gastos por categoria
6. Filtrar por mes
7. Exportar CSV
8. Eliminar movimiento
9. Salir
```

Ejemplo de gasto:

```text
Fecha: 2026-05-14
Descripcion: Supermercado
Categoria: comida
Monto: 35000
```

## Ejecutar pruebas

```powershell
python -m unittest discover -s tests
```

## Datos locales

Los movimientos se guardan en:

```text
data/movimientos.json
```

Los archivos exportados se guardan en:

```text
exports/movimientos.csv
```

Estas carpetas estan ignoradas por Git para no subir datos personales al repositorio.

## Seguridad

- Los movimientos en `data/` y exportaciones en `exports/` estan ignorados por Git.
- No subas archivos CSV o JSON con datos financieros personales.
- GitHub Actions usa permisos minimos de lectura para ejecutar pruebas.
- Dependabot revisa las acciones de GitHub cada semana.

## Habilidades que demuestra

- Manejo de listas, diccionarios, funciones y modulos.
- Lectura y escritura de archivos JSON.
- Exportacion de datos a CSV.
- Separacion de responsabilidades en varios archivos.
- Pruebas automatizadas con `unittest`.
- Automatizacion de tests con GitHub Actions.

## Proximas mejoras

- Agregar categorias predefinidas.
- Agregar presupuesto mensual.
- Crear graficos de gastos.
- Migrar almacenamiento a SQLite.
- Crear una API con FastAPI.
