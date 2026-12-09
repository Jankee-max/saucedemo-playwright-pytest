# SauceDemo – Pruebas automatizadas con Playwright + Pytest

Proyecto de automatización de pruebas E2E sobre [SauceDemo](https://www.saucedemo.com/), una tienda en línea de práctica creada por Sauce Labs. Valida los flujos principales de un e-commerce (login, inventario, carrito y checkout) con **Python, Playwright y Pytest**, e incluye un bug real encontrado y documentado.

## 🎯 Objetivo

- Validar el inicio de sesión con distintos tipos de usuario (válido, bloqueado, con fallas).
- Verificar el ordenamiento de productos y el carrito.
- Completar el flujo de compra de principio a fin.
- Encontrar y documentar defectos usando usuarios de prueba con fallas.

## 🛠️ Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.14 | Lenguaje de las pruebas |
| Playwright (pytest-playwright) | Automatización del navegador |
| Pytest | Framework de pruebas y ejecución |
| pytest-html | Reporte HTML de resultados |
| Git y GitHub | Control de versiones |

## 🗂️ Estructura del proyecto

```
saucedemo-playwright-pytest/
├── tests/              # 10 tests automatizados, un archivo por caso
├── bug-reports/        # Reportes detallados de bugs con evidencia
├── requirements.txt    # Dependencias del proyecto
└── README.md
```

## ✅ Casos de prueba

| ID | Módulo | Caso | Resultado esperado | Estado |
|---|---|---|---|---|
| TC-01 | Login | Inicio de sesión con `standard_user` | Redirige al inventario de productos | ✅ |
| TC-02 | Login | Inicio de sesión con `locked_out_user` | Muestra mensaje de usuario bloqueado | ✅ |
| TC-03 | Login | Contraseña incorrecta | Muestra mensaje de error de credenciales | ✅ |
| TC-04 | Login | Campos vacíos | Muestra mensaje de campo requerido | ✅ |
| TC-05 | Inventario | Ordenar productos por precio (menor a mayor) | Los productos quedan ordenados correctamente | ✅ |
| TC-06 | Carrito | Agregar un producto | El contador del carrito aumenta a 1 | ✅ |
| TC-07 | Carrito | Eliminar un producto | El contador del carrito desaparece | ✅ |
| TC-08 | Checkout | Compra completa con `standard_user` | Muestra confirmación de pedido | ✅ |
| TC-09 | Checkout | Checkout sin código postal | Muestra mensaje de código postal requerido | ✅ |
| TC-10 | Checkout | Compra completa con `error_user` | Muestra confirmación de pedido | ❌ |

> Estados: ✅ Pasa · ❌ Falla (bug encontrado)

**Resultado de la ejecución:** 9 pasan · 1 falla (BUG-01)

## 🐞 Hallazgos

| ID | Descripción | Severidad | Usuario | Evidencia |
|---|---|---|---|---|
| [BUG-01](bug-reports/BUG-01-checkout-error-user.md) | El checkout no se completa con `error_user` | Alta | `error_user` | Captura en el reporte |

## ▶️ Cómo ejecutar el proyecto

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/Jankee-max/saucedemo-playwright-pytest.git
   cd saucedemo-playwright-pytest
   ```
2. Crear y activar un entorno virtual:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```
3. Instalar dependencias y navegadores:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```
4. Ejecutar las pruebas:
   ```bash
   pytest              # sin abrir el navegador
   pytest --headed     # viendo el navegador
   ```
5. Generar el reporte HTML y capturas de los fallos:
   ```bash
   pytest --html=report.html --screenshot only-on-failure
   ```

## 📚 Aprendizajes

**Sobre automatización con Playwright**
- Playwright espera automáticamente a que los elementos estén listos antes de interactuar, así que no hacen falta esperas manuales como en Selenium.
- Usé selectores `data-test`, que son más estables que las clases CSS porque existen específicamente para pruebas.
- Diferencia entre verificaciones: `to_have_text` exige el texto exacto, `to_contain_text` acepta una parte y `to_be_hidden` confirma que un elemento no se muestra.
- Para validar el orden de precios, convertí los textos en números y comparé la lista con su versión ordenada (`sorted`).

**Sobre pruebas y calidad**
- Combiné casos positivos (lo que debe funcionar) y negativos (errores esperados, como campos vacíos o usuario bloqueado).
- Un test que pasa también tiene valor: protege la funcionalidad contra regresiones en cambios futuros.
- Distinguir un error del código de prueba (por ejemplo, `NameError` o `SyntaxError`) de un bug real de la aplicación es clave antes de reportar.
- Al comparar el mismo flujo con `standard_user` y `error_user`, aislé el defecto y confirmé que depende del usuario.

**Sobre el entorno y las herramientas**
- Pytest solo encuentra archivos y funciones que empiezan con `test_`, e ignora la carpeta del entorno virtual.
- Cada archivo necesita sus propias importaciones.
- Flujo de Git: `commit` guarda los cambios en local y `push` los sube a GitHub.

## 💬 Preguntas frecuentes de entrevista

**¿Cómo encontraste el bug?**
Automaticé el checkout con `standard_user` y pasó. Luego repetí el mismo flujo con `error_user` y falló al finalizar la compra. Al ser los mismos pasos con distinto usuario, el defecto queda aislado y es reproducible. Lo documenté con pasos, resultado esperado, resultado real, entorno y captura.

**¿Cómo sabes si un fallo es un bug o un error de tu test?**
Leo el mensaje de error: la línea marcada con `>` indica dónde se rompió y la línea con `E` indica por qué. Si es un error de Python (`NameError`, `SyntaxError`, indentación), el problema está en mi código. Si la verificación falla porque la aplicación no responde como debería, y lo reproduzco a mano, es un bug.

**¿Por qué Playwright?**
Ya había trabajado con Selenium en un proyecto anterior. Playwright reduce el código de esperas porque espera automáticamente los elementos, es rápido y permite tomar capturas en los fallos con una sola opción.

**¿Qué mejoraría?**
Aplicaría Page Object Model para no repetir selectores, crearía una función o fixture de login reutilizable, centralizaría los datos de prueba y configuraría GitHub Actions para correr los tests en cada push.



## 👤 Autor

**Sebastián Carmona Espinal** – QA Engineer
[GitHub](https://github.com/Jankee-max) · [LinkedIn](https://www.linkedin.com/in/sebastian-carmona-espinal7)