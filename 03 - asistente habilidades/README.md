
# Asistente modular de habilidades

Asistente interactivo de consola desarrollado en Python mediante programación orientada a objetos.

El proyecto permite definir diferentes habilidades y ejecutarlas a través de un sistema modular de comandos, facilitando la incorporación de nuevas funcionalidades.

## Habilidades

- Conversión de divisas.
- Recuento de vocales.
- Detección de palíndromos.
- Gestión de listas de la compra.
- Gestión de habilidades con múltiples subcomandos.

## Arquitectura

| Clase | Descripción |
|---|---|
| `Habilidad` | Clase base para definir nuevas habilidades |
| `Divisas` | Conversión entre divisas mediante una tasa configurable |
| `Contador` | Recuento de vocales |
| `DetectorPalindromos` | Detección de palíndromos |
| `HabilidadSubcomandos` | Gestión de habilidades con múltiples acciones |
| `ListaDeLaCompra` | Gestión de productos |
| `ListaCompraP2` | Implementación avanzada de la lista de la compra, pendiente de completar |
| `Menu` | Registro y ejecución de habilidades |

## Menús alternativos

| Clase | Descripción |
|---|---|
| `Menu` | Comandos separados por espacios |
| `MenuComas` | Comandos y argumentos separados por comas |
| `MenuPrompt` | Menú con símbolo de entrada personalizable |
| `MenuPreguntas` | Introducción guiada de comandos y argumentos |

## Cómo ejecutarlo

Requiere Python 3.10 o superior.

```bash
python habilidades.py
```

Ejemplos de comandos para las habilidades de conversión:

```text
ayuda
bitcoin2euro 1
euro2bitcoin 1000
ayuda bitcoin2euro
salir
```

El archivo también contiene funciones para probar los distintos tipos de menús.

## Conceptos trabajados

Programación orientada a objetos · Herencia · Polimorfismo · Modularización · Diccionarios de funciones · Gestión de excepciones · Interpretación de comandos mediante shlex

## Estado

Algunas habilidades están definidas pero no registradas en el menú principal. La integración de los subcomandos de la lista de la compra está pendiente de completar.
