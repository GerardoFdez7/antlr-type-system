# antlr-type-system

## Video explicativo

<p align="center">
    <a href="https://youtu.be/Rk3yUANUsik?t=10">
        <img src="https://img.youtube.com/vi/Rk3yUANUsik/hqdefault.jpg" alt="Captura del video explicativo" width="720">
    </a>
</p>

## Ejecutar

1. Construir la imagen:
```
docker build --rm . -t antlr-type-system-image
```
2. Ejecutar el caso correcto:
```
docker run --rm -v "${PWD}\program:/program" antlr-type-system-image bash -lc "cd /program && antlr -Dlanguage=Python3 -visitor -listener SimpleLang.g4 && python3 Driver.py program_test_pass.txt && python3 DriverListener.py program_test_pass.txt"
```
3. Ejecutar el caso incorrecto:
```
docker run --rm -v "${PWD}\program:/program" antlr-type-system-image bash -lc "cd /program && python3 Driver.py program_test_no_pass.txt && python3 DriverListener.py program_test_no_pass.txt"
```

## Archivos importantes

- Gramática extendida en `program/SimpleLang.g4`.
- Analizador con Visitor en `program/Driver.py` y `program/type_check_visitor.py`.
- Analizador con Listener en `program/DriverListener.py` y `program/type_check_listener.py`.
- Tipos base en `program/custom_types.py`.
- Casos de prueba `pass` y `no_pass`.
- Soporte para Docker como en el laboratorio.

## Extensiones realizadas

Se agregaron estas operaciones a la gramática:

- Módulo `%`.
- Comparación `==` y `!=`.
- Operaciones lógicas `&&` y `||`.

Con eso, el sistema de tipos puede validar al menos estos conflictos:

- Operaciones aritméticas con tipos no numéricos.
- Módulo aplicado a valores que no sean enteros.
- Comparaciones entre tipos incompatibles.
- Operaciones lógicas con valores que no sean booleanos.

## Explicación breve

### Gramática

El archivo `.g4` define el lenguaje de entrada. `prog` es la regla inicial, `stat` representa una instrucción y `expr` agrupa expresiones con distintas precedencias. Las etiquetas como `# MulDiv` o `# Compare` permiten que ANTLR genere contextos específicos para Visitor y Listener.

### Visitor

El Visitor evalúa el árbol de parseo de abajo hacia arriba. Cada método `visit...` devuelve el tipo resultante de la expresión y detiene la ejecución si encuentra una combinación inválida.

### Listener

El Listener recorre el árbol y guarda los tipos en un diccionario. Al salir de cada nodo comprueba si los operandos son compatibles y acumula errores para reportarlos al final.

## Por qué pasa o no pasa

- `program_test_pass.txt` pasa porque usa combinaciones válidas: números con números, módulo entre enteros, comparación entre tipos compatibles y booleanos con booleanos.
- `program_test_no_pass.txt` no pasa porque mezcla tipos incompatibles, por ejemplo números con texto, módulo con decimales, comparaciones entre booleanos y números, y operaciones lógicas con enteros.
