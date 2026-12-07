
# Gestor de listas de la compra

Aplicación de consola para gestionar productos de una lista de la compra, desarrollada mediante dos enfoques: programación procedural y programación orientada a objetos.

## Funcionalidades

- Inserción y eliminación de productos.
- Gestión de precios, categorías, etiquetas y prioridades.
- Cambio de estado entre comprado y pendiente.
- Filtrado por categorías, etiquetas y estado de compra.
- Ordenación de productos por prioridad.
- Representación de prioridades mediante asteriscos.

## Implementaciones

| Archivo | Descripción |
|---|---|
| `listadelacompra.py` | Implementación mediante funciones, listas y diccionarios |
| `listadelacompra_clases.py` | Refactorización mediante las clases Producto y ListaCompra |

## Modelo de datos

Cada producto contiene los siguientes atributos:

- Nombre
- Precio
- Categoría
- Etiquetas
- Prioridad
- Estado de compra

## Cómo ejecutarlo

Versión mediante funciones:

```bash
python listadelacompra.py
```

Versión orientada a objetos:

```bash
python listadelacompra_clases.py
```

## Ejemplo de uso

Ejemplo para la versión mediante funciones:

```text
insertar Garbanzos; 0.68; Alimentación; cocido,hummus; 3
insertar Leche; 1.20; Alimentación; desayuno; 5
mostrar
comprado 0
mostrar
borrar 1
ayuda
salir
```

## Conceptos trabajados

Listas · Diccionarios · Tuplas · Conjuntos · Algoritmos de ordenación · Filtrado de datos · Clases y objetos · Programación orientada a objetos

## Estado

La versión orientada a objetos está pendiente de completar su refactorización y unificar la representación de los productos. Algunas operaciones pueden presentar errores.
