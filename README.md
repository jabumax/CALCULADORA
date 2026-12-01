#  Calculadora Matemática Avanzada (Suite Interactiva)

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-1f6aa5)
![SymPy](https://img.shields.io/badge/Math-SymPy-3b5526)
![Matplotlib](https://img.shields.io/badge/Plots-Matplotlib-orange)
![License](https://img.shields.io/badge/License-MIT-green)

Aplicación de escritorio interactiva desarrollada en **Python** con una interfaz moderna estilo GeoGebra. Permite resolver operaciones simbólicas y numéricas paso a paso, renderizar resultados en tipografía matemática real ($\LaTeX$) y visualizar gráficas en 2D y 3D.

---

##  Características Principales

* ** Interfaz Adaptable:** Construida con `CustomTkinter`, cuenta con navegación superior mediante pestañas (`CTkSegmentedButton`) y soporte dinámico para **Modo Claro (LightMode)** y **Modo Oscuro (DarkMode)**.
* ** Renderizado Matemático Real ($\LaTeX$):** Conversión en memoria de expresiones simbólicas a imágenes transparentes mediante `Matplotlib` sin necesidad de instalar motores $\LaTeX$ externos.
* ** Arquitectura Modular:** Separación limpia entre la interfaz gráfica (`gui/`) y la lógica matemática (`modules/`).

---

##  Módulos Incluidos

### 1.  Álgebra Simbólica (`Algebra`)
* Renderizado limpio de expresiones y ecuaciones.
* **Operaciones disponibles:** Simplificar, Despejar variables (lineales y cuadráticas), Factorizar y Desarrollar Productos Notables.
* Botonera rápida de acceso a potencias, raíces, funciones trigonométricas y constantes.

### 2.  Matrices (`matrices`)
* Creación y almacenamiento en memoria de múltiples matrices ($A, B, C, \dots$) con dimensiones personalizables ($2\times2$, $3\times3$, $2\times3$, etc.).
* **Comandos tipo CAS:** Evaluación directa de expresiones como `det(A)=`, `inv(A)`, `trans(A)`, `rref(A)`, `rango(A)`, `traza(A)`, sumas (`A + B`) y productos (`A * B`).

### 3.  Gráficas 2D y 3D (`graficas`)
* Trazado simultáneo de múltiples funciones $f(x), g(x)$ en plano cartesiano 2D y superficies $f(x, y)$ en 3D.
* Cálculo automático de **puntos de intersección** ($f \cap g$) y operaciones entre funciones ($f+g$, $f-g$, $f \cdot g$, $f/g$).
* Barra de herramientas interactiva integrada (zoom, desplazamiento y exportación de imagen).

### 4.  Secciones Cónicas (`conicas`)
* Análisis automático de ecuaciones generales o canónicas de segundo grado mediante el discriminante $B^2 - 4AC$.
* Identificación de **Circunferencia, Elipse, Parábola e Hipérbola**, calculando centro, vértices, focos, semiejes, excentricidad, radio y directriz.
* Graficación de la curva implícita $f(x, y) = 0$ junto con sus puntos notables.

### 5. $\lim$ Cálculo de Límites (`limites`)
* Evaluación de límites bilaterales (`+-`) y laterales (`+` / `-`), incluyendo límites al infinito (`oo`, `-oo`).
* Verificación de existencia comparando límites laterales ($L^-$ y $L^+$) y gráfica del comportamiento alrededor del punto de tendencia.

---

## 🛠️ Stack Tecnológico

| Librería  | Propósito en el proyecto |
| :--- | :--- |
| **`customtkinter`** | Interfaz gráfica de usuario (GUI) moderna y responsiva |
| **`sympy`** | Cálculo simbólico, álgebra, límites, determinantes y generación de $\LaTeX$ |
| **`matplotlib`** | Graficación 2D/3D y renderizado de fórmulas $\LaTeX$ en memoria |
| **`numpy`** | Evaluación numérica de arreglos y mallas 2D/3D |
| **`Pillow (PIL)`** | Procesamiento de imágenes renderizadas para `CustomTkinter` |
| **`openpyxl`** | Generación y exportación de reportes a Excel (`.xlsx`) |

---

## 📂 Estructura del Proyecto

```text
CalculadoraMatematica/
│
├── gui/                     # Vistas e interfaz gráfica (CTkFrame)
│   ├── __init__.py
│   ├── algebra.py           # Vista del módulo de Álgebra
│   ├── matrices.py          # Vista del módulo de Matrices
│   ├── graficas.py          # Vista de Gráficas 2D/3D
│   ├── conicas.py           # Vista de Secciones Cónicas
│   └── limites.py           # Vista de Cálculo de Límites
│
├── modules/                 # Lógica matemática y backend (SymPy / NumPy)
│   ├── __init__.py
│   ├── algebramod.py        # Procesamiento algebraico
│   ├── matricesmod.py       # Memoria y álgebra lineal
│   ├── graficasmod.py       # Evaluación de funciones e intersecciones
│   ├── conicasmod.py        # Clasificación y propiedades de cónicas
│   └── limitesmod.py        # Cálculo de límites laterales y al infinito
│
├── main.py                  # Punto de entrada de la aplicación
├── requirements.txt         # Dependencias del proyecto
└── README.md                # Documentación principal
```

---

##  Instalación y Ejecución

### Opción 1: Ejecutar desde el código fuente

1. **Clona este repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/CalculadoraMatematica.git
   cd CalculadoraMatematica
   ```

2. **Crea y activa un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   # En macOS/Linux:
   source .venv/bin/activate
   ```

3. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
   *(O instálalas directamente con: `pip install customtkinter sympy matplotlib numpy pillow openpyxl`)*

4. **Ejecuta la aplicación:**
   ```bash
   python main.py
   ```

### Opción 2: Compilar como ejecutable (`.exe` en Windows)

Si deseas generar un archivo ejecutable independiente con **PyInstaller**, incluye los recursos internos de `customtkinter`:

```bash
pyinstaller --noconfirm --onedir --windowed --add-data "RUTA_A_CUSTOMTKINTER;customtkinter/" main.py
```
El ejecutable resultante se generará en `dist/main/main.exe`.

---

##  Ejemplos Rápidos de Sintaxis

| Módulo | Entrada de ejemplo | Resultado esperado |
| :--- | :--- | :--- |
| **Álgebra (Despejar)** | `2x^2 - 8 = 0` *(Var: `x`)* | $x_1 = -2, \quad x_2 = 2$ |
| **Álgebra (Factorizar)** | `x^2 + 5x + 6` | $(x + 2)(x + 3)$ |
| **Matrices** | `det(A)=` o `A * B` | Determinante o producto matricial en $\LaTeX$ |
| **Gráficas 2D / 3D** | `x^2 - 4` y `x + 2` / `sin(sqrt(x^2 + y^2))` | Curvas 2D con intersecciones / Superficie 3D |
| **Cónicas** | `x^2 + y^2 - 4x + 2y - 11 = 0` | Circunferencia con $C(2, -1)$ y radio $r = 4$ |
| **Límites** | `sin(x)/x` cuando $x \to 0$ (`+-`) | $\lim_{x \to 0} \left(\frac{\sin(x)}{x}\right) = 1$ |

---


##  Contribuciones y Autoría

Proyecto desarrollado como suite educativa para cálculo simbólico y visualización matemática en Python.