Esta aplicación de consola gestiona un inventario dinámico utilizando diccionarios, validación de tipos de datos y un sistema de seguridad avanzado mediante decoradores.

🛠️ Arquitectura del Código
1. Capa de Seguridad (Decorador)
El sistema utiliza un decorador avanzado para restringir el acceso a funciones críticas.

Función requerir_password: Actúa como un "escudo". No permite que la función generar_reporte se ejecute a menos que el usuario coincida con la admin_pass definida al inicio.

Abstracción: Separa la lógica de autenticación de la lógica de negocio, haciendo el código más limpio y escalable.

2. Configuración e Inicialización
Al arrancar, el programa solicita al usuario establecer las reglas del juego:

admin_pass: Contraseña dinámica definida en tiempo de ejecución.

inventario: Se migró de una lista simple a un Diccionario ({}), permitiendo la estructura { "producto": precio }.

🚀 Flujo de Operación
A. Registro y Validación de Datos
El sistema implementa un bucle while True con múltiples filtros de integridad para evitar datos basura:

Limpieza de entrada: Uso de .strip() para eliminar espacios accidentales.

Filtro Nominal: Uso de .isdigit() para asegurar que los productos no sean solo números.

Gestión de Excepciones (try-except):

Previene el cierre del programa si el usuario ingresa caracteres no numéricos en el precio.

Valida que los precios sean flotantes (decimales).

Regla de Negocio: Bloqueo de precios negativos mediante una estructura condicional.

B. Salida de Datos (Reporte Protegido)
La función generar_reporte procesa los datos del diccionario para entregar métricas clave:

Conteo de Stock: Utiliza len() para determinar la cantidad de artículos únicos.

Valorización: Utiliza sum() sobre los valores del diccionario para calcular el capital total invertido.

Formateo: Aplica .capitalize() para que los nombres luzcan profesionales en la terminal.



