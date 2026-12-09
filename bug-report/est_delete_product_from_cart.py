# BUG-01 – El checkout no se completa con `error_user`

| Campo | Detalle |
|---|---|
| **ID** | BUG-01 |
| **Caso de prueba** | TC-10 – Checkout completo con `error_user` |
| **Módulo** | Checkout |
| **Severidad** | Alta – impide finalizar la compra |
| **Prioridad** | Alta |
| **Estado** | Abierto |
| **Reportado por** | Sebastián Carmona Espinal |
| **Fecha** | 9 de diciembre de 2026 |

## Entorno

- **Sitio:** https://www.saucedemo.com/
- **Sistema operativo:** Windows 11
- **Navegador:** Chromium (Playwright)
- **Herramientas:** Python 3.14.7, pytest 9.2.0, pytest-playwright 0.10.0

## Precondiciones

- Usuario: `error_user`
- Contraseña: `secret_sauce`

## Pasos para reproducir

1. Ir a https://www.saucedemo.com/
2. Iniciar sesión con `error_user` / `secret_sauce`.
3. Agregar al carrito el producto **Sauce Labs Backpack**.
4. Abrir el carrito y dar clic en **Checkout**.
5. Llenar First Name, Last Name y Postal Code, y dar clic en **Continue**.
6. En la página de resumen, dar clic en **Finish**.

## Resultado esperado

Se muestra la página de confirmación con el mensaje **"Thank you for your order!"**.

## Resultado real

Al dar clic en **Finish**, la página permanece en el resumen del checkout y no se muestra la confirmación del pedido.

## Comparación

Con `standard_user`, los mismos pasos completan la compra correctamente (TC-08 ✅). El fallo ocurre solo con `error_user`.

## Evidencia

- Test automatizado: `tests/test_checkout_error_user.py`
- Captura de pantalla: _(agregar)_