# Turbo Speedway – Port en Python (Vista Cenital)

Port jugable multiplataforma (Windows y Linux) inspirado en **Turbo Speedway** (1995), un juego de carreras checo para MS-DOS. Proyecto final de *Tópicos de Programación*.

> **Alcance:** este proyecto es una **reimplementación** de la jugabilidad observada en el original, apoyada en el análisis del ejecutable. No es una traducción línea por línea del código decompilado ni reutiliza los recursos gráficos originales (ver [Gráficos](#gráficos-recreación-procedural)).

---

## 1. Juego original

| Dato | Valor |
|---|---|
| Título | Turbo Speedway |
| Año | 1995 |
| Plataforma | MS-DOS |
| Ejecutable analizado | `SPEEDWAY.EXE` |
| Formato | MZ (16 bits, modo real) |
| Tamaño | 33.6 KB |
| Recursos gráficos | Archivos `.SD3` (formato propietario) |

## 2. Proceso de ingeniería inversa

### Herramientas
- **Ghidra** (análisis estático y decompilación)
- **Game Extractor** (intento de extracción de recursos)

### Procedimiento con Ghidra
1. Crear un proyecto nuevo e importar `SPEEDWAY.EXE`.
2. Seleccionar el formato **MZ (Old-style DOS Executable)**.
3. Configurar el lenguaje como **`x86:LE:16:Real Mode`**.
4. Ejecutar el análisis automático (*Auto Analyze*).
5. Revisar el decompilador (pseudocódigo C) y localizar las llamadas a interrupciones del sistema.

### Hallazgos
- **`INT 10h`** (BIOS de video): inicialización del modo gráfico y salida de pantalla.
- **`INT 16h`** (BIOS de teclado): lectura de las teclas de control.
- [COMPLETAR: direcciones/funciones donde aparecen, p. ej. `FUN_xxxx:yyyy`]
- [COMPLETAR: bucle principal, manejo del temporizador, lógica de velocidad, etc.]

### Equivalencias con el port

| Original (MS-DOS) | Port (Python) |
|---|---|
| `INT 10h` – video | `pygame.display` / `pygame.draw` |
| `INT 16h` – teclado | `pygame.key.get_pressed()` |
| Bucle principal en modo real | `while True` con `Clock.tick(60)` |
| [COMPLETAR] | [COMPLETAR] |

## 3. Gráficos: recreación procedural

Se intentó extraer los gráficos de los archivos `.SD3` con **Game Extractor**, pero el formato es **propietario y comprimido** y la herramienta no lo reconoce. Descifrar el formato por completo habría requerido un trabajo de ingeniería inversa independiente (analizar la rutina de descompresión dentro del `.EXE`), fuera del alcance del proyecto.

En su lugar, los gráficos se **generan por código** con `pygame.draw`:

- Pista de asfalto, bordes y césped dibujados con rectángulos.
- Coche dibujado sobre una superficie temporal y rotado con `pygame.transform.rotate`.
- HUD con velocímetro, temporizador y récord.

Ventajas: el proyecto no depende de archivos binarios propietarios, evita redistribuir material con derechos de autor y es fácil de ejecutar y modificar.

## 4. Jugabilidad implementada

- Vista cenital (top-down).
- Movimiento por trigonometría: `x += sin(θ)·v`, `y -= cos(θ)·v`.
- Aceleración, freno/reversa y fricción.
- Giro solo cuando el coche está en movimiento.
- Límites de pista (el coche no sale del asfalto).
- Temporizador de 60 segundos y velocímetro.

### Controles

| Tecla | Acción |
|---|---|
| ↑ | Acelerar |
| ↓ | Frenar / reversa |
| ← / → | Girar |

## 5. Requisitos

- Python 3.8 o superior
- [pygame-ce](https://pyga.me/)

## 6. Ejecución

### Linux

```bash
git clone <URL-DEL-REPOSITORIO>
cd <NOMBRE-DEL-REPOSITORIO>

# Recomendado (obligatorio en Debian 12+/Ubuntu 23.04+ por PEP 668)
python3 -m venv venv
source venv/bin/activate

pip3 install pygame-ce
python3 main.py
```

Si `python3 -m venv` falla: `sudo apt install python3-venv`.
Instalación directa (solo si tu distribución lo permite): `pip3 install pygame-ce`.

### Windows

```bat
git clone <URL-DEL-REPOSITORIO>
cd <NOMBRE-DEL-REPOSITORIO>

py -m venv venv
venv\Scripts\activate

pip install pygame-ce
py main.py
```

> No instales `pygame` y `pygame-ce` a la vez; entran en conflicto.

## 7. Estructura

```
.
├── main.py
└── README.md
```

## 8. Limitaciones

- No es una copia exacta del original: física, pista y gráficos son aproximaciones.
- Una sola pista rectangular, sin oponentes ni detección de vueltas.
- El récord del HUD es estático.

## 9. Aviso legal

*Turbo Speedway* pertenece a sus respectivos autores/titulares. Este repositorio es un proyecto académico, **no incluye** archivos ni recursos del juego original y no tiene fines comerciales.
