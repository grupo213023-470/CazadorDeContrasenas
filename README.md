# 🔐 Proyecto Final — Cazador de Contraseñas  
## Fase 5 — Programación Orientada a Objetos (POO)

Sistema interactivo desarrollado en **Python** utilizando el paradigma de **Programación Orientada a Objetos (POO)** y la librería gráfica **Tkinter**.  

El proyecto fue realizado como actividad final del curso de Programación de la **Universidad Nacional Abierta y a Distancia (UNAD)**.

El usuario asume el rol de un **Cazador de Contraseñas**, cuya misión es generar claves válidas para abrir distintos tipos de cofres y obtener la mayor cantidad de puntos posible.

---

# 🎮 Descripción del Juego

El jugador debe ingresar una longitud válida para generar una contraseña aleatoria segura.

Dependiendo de la calidad de la contraseña generada, el sistema entregará un tipo de cofre distinto:

| Tipo de Cofre | Puntaje |
|---|---|
| 🟢 Común | +10 |
| 🔵 Raro | +25 |
| 🟡 Legendario | +50 |
| 🔴 Maldito | -20 |

El objetivo es acumular la mayor cantidad de puntos abriendo cofres válidos.

---

# 🚀 Características Principales

## ✅ Generación Automática de Contraseñas
El sistema genera contraseñas aleatorias según la longitud indicada por el usuario.

Las claves incluyen:

- Letras mayúsculas
- Letras minúsculas
- Números
- Caracteres especiales

---

## ✅ Validación de Seguridad

Todas las contraseñas deben cumplir obligatoriamente con:

- Mínimo 8 caracteres
- Al menos una letra mayúscula
- Al menos una letra minúscula
- Al menos un número
- Al menos un carácter especial
- No repetir caracteres

Caracteres especiales permitidos:

```python
¿¡?=)(/¨*+-%&$#!.
```

---

## ✅ Manejo de Excepciones

El proyecto implementa excepciones personalizadas para mejorar la robustez del software:

- `LongitudInvalidaError`
- `DatoNoNumericoError`

Esto evita fallos del sistema cuando el usuario ingresa datos incorrectos.

---

# 🌟 Funcionalidades Innovadoras

Con el objetivo de alcanzar el nivel alto de creatividad en la rúbrica de evaluación, se implementaron las siguientes mejoras:

---

## 🎨 Interfaz Gráfica Moderna

La aplicación fue desarrollada completamente con la librería:

- Tkinter

Incluye:

- Ventana centrada automáticamente
- Tema oscuro
- Panel de estadísticas
- Área dinámica de mensajes

---

## 🌙 Modo Oscuro

La interfaz utiliza:

- Fondo negro
- Texto blanco
- Diseño visual moderno

Mejorando la estética y experiencia de usuario.

---

## 🎯 Modo Desafío — “Caza el Botón”

El juego incluye un modo especial de dificultad donde el botón principal se mueve aleatoriamente cuando el usuario intenta presionarlo.

Esto añade:

- Interactividad
- Dificultad
- Dinamismo

---

## 📊 Sistema de Estadísticas

El programa registra en tiempo real:

- Puntaje total
- Cantidad de cofres comunes
- Cantidad de cofres raros
- Cantidad de cofres legendarios
- Cantidad de cofres malditos

---

## 📌 Menú Superior

La aplicación cuenta con un menú que permite:

- Activar modo normal
- Activar modo aleatorio
- Visualizar información del proyecto

---

# 🛠️ Programación Orientada a Objetos (POO)

El sistema fue desarrollado aplicando los principales conceptos de POO:

---

## 🔹 Encapsulamiento

Las clases almacenan atributos y métodos relacionados con su funcionalidad.

---

## 🔹 Herencia

La clase `Cofre` funciona como superclase de:

- `CofreComun`
- `CofreRaro`
- `CofreLegendario`
- `CofreMaldito`

---

## 🔹 Polimorfismo

Cada tipo de cofre redefine su comportamiento mediante el uso de `super()`.

---

## 🔹 Abstracción

Los métodos separan la lógica del sistema:

- Generación de claves
- Validación
- Interfaz gráfica
- Control del juego

---

# 📦 Estructura del Proyecto

```bash
📁 Proyecto
│
├── main.py
├── README.md
└── Evidencias.pdf
```

---

# 🧩 Clases Implementadas

## 🔐 Clase `Contrasena`

Responsable de:

- Generar contraseñas aleatorias
- Validar requisitos de seguridad

---

## 📦 Clase `Cofre`

Clase padre utilizada mediante herencia para representar distintos tipos de cofres.

---

## 🎮 Clase `JuegoCazador`

Clase principal encargada de:

- Control del juego
- Interfaz gráfica
- Puntajes
- Eventos
- Estadísticas

---

# ▶️ Instalación y Ejecución

## Requisitos

- Python 3.12 o superior

---

## Ejecutar el programa

```bash
python main.py
```

---

# 📸 Evidencias

El proyecto incluye:

- Capturas de ejecución
- Documento PDF
- Video explicativo en YouTube

En el video se explica:

- Código fuente
- Funcionamiento
- Ejecución completa del sistema

---

# 👨‍💻 Autor

## Estudiante
Armando Guillermo Trout Garcia

## Curso
Programación — Código 213023

## Grupo
213023_470

## Programa
Ingeniería Electrónica

## Universidad
Universidad Nacional Abierta y a Distancia — UNAD

---

# ⚖️ Licencia y Uso Académico

Este proyecto fue desarrollado exclusivamente con fines académicos.

Se prohíbe la copia total o parcial del código sin autorización del autor, de acuerdo con las políticas de plagio establecidas por la UNAD.

---

# ⭐ Proyecto desarrollado en Python + Tkinter + POO