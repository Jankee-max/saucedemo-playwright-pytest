# SauceDemo – Pruebas automatizadas con Playwright + Pytest

![Tests](https://github.com/Jankee-max/saucedemo-playwright-pytest/actions/workflows/tests.yml/badge.svg)

Proyecto de automatización de pruebas E2E sobre [SauceDemo](https://www.saucedemo.com/), una tienda en línea de práctica creada por Sauce Labs. El objetivo es validar los flujos principales de un e-commerce (login, inventario, carrito y checkout) usando **Python, Playwright y Pytest**, con ejecución automática en **GitHub Actions**.

## 🎯 Objetivo

- Validar el inicio de sesión con distintos tipos de usuario (válido, bloqueado, con fallas).
- Verificar el inventario, el ordenamiento de productos y el carrito.
- Completar el flujo de compra de principio a fin.
- Ejecutar las pruebas automáticamente en cada `push` mediante CI/CD.

## 🛠️ Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.x | Lenguaje de las pruebas |
| Playwright | Automatización del navegador |
| Pytest | Framework de pruebas y ejecución |
| pytest-html | Reporte HTML de resultados |
| GitHub Actions | Integración continua (CI) |

## 🗂️ Estructura del proyecto

```
saucedemo-playwright-pytest/
├── pages/                  # Page Object Model
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
├── data/
│   └── users.py            # Usuarios y datos de prueba
├── conftest.py             # Fixtures compartidas
├── requirements.txt
├── .github/workflows/
│   └── tests.yml           # Pipeline de CI
└── README.md
```

## ✅ Casos de prueba

| ID | Módulo | Caso | Resultado esperado | Estado |
|---|---|---|---|--------|
| TC-01 | Login | Inicio de sesión con `standard_user` | Redirige al inventario de productos | ✅     |
| TC-02 | Login | Inicio de sesión con `locked_out_user` | Muestra mensaje de usuario bloqueado | ✅     |
| TC-03 | Login | Contraseña incorrecta | Muestra mensaje de error de credenciales | ✅     |
| TC-04 | Login | Campos vacíos | Muestra mensaje de campo requerido | ✅     |
| TC-05 | Inventario | Ordenar productos por precio (menor a mayor) | Los productos quedan ordenados correctamente | ✅     |
| TC-06 | Carrito | Agregar un producto | El contador del carrito aumenta en 1 | ✅     |
| TC-07 | Carrito | Eliminar un producto | El producto desaparece del carrito | ✅        |
| TC-07 | Carrito | Eliminar un producto | El producto desaparece del carrito | ✅        |
| TC-08 | Checkout | Compra completa con datos válidos | Muestra confirmación de pedido | ⏳     |
| TC-09 | Checkout | Checkout sin código postal | Muestra mensaje de campo requerido | ⏳     |

> Estados: ✅ Pasa · ❌ Falla (bug) · ⏳ Pendiente

## 🐞 Hallazgos

_Por completar a medida que se ejecuten las pruebas (por ejemplo, comportamientos de `problem_user` o `performance_glitch_user`)._

| ID | Descripción | Severidad | Usuario | Evidencia |
|---|---|---|---|---|
 [BUG-01](bug-reports/BUG-01-checkout-error-user.md) | El checkout no se completa con error_user | Alta | error_user | Captura en el reporte |

## ▶️ Cómo ejecutar el proyecto

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/Jankee-max/saucedemo-playwright-pytest.git
   cd saucedemo-playwright-pytest
   ```
2. Crear y activar un entorno virtual:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```
3. Instalar dependencias y navegadores:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```
4. Ejecutar las pruebas:
   ```bash
   pytest
   ```
5. Generar el reporte HTML:
   ```bash
   pytest --html=report.html
   ```

## 🔄 Integración continua

Las pruebas se ejecutan automáticamente con GitHub Actions en cada `push` y `pull request` a la rama `main`. El resultado se puede ver en la pestaña **Actions** del repositorio.

## 📚 Aprendizajes

_

## 👤 Autor

**Sebastián Carmona Espinal** – QA Engineer
[GitHub](https://github.com/Jankee-max) · [LinkedIn](https://www.linkedin.com/in/sebastian-carmona-espinal7)
