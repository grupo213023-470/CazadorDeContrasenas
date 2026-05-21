# Juego Cazador de Contraseñas

Proyecto final desarrollado en Python para el curso de Programación de la Universidad Nacional Abierta y a Distancia (UNAD).

El programa consiste en un juego interactivo orientado a objetos donde el usuario debe generar contraseñas válidas para abrir cofres y acumular puntos.

---

# Información académica
- **Autor:** Armando Trout Garcia
- **Universidad:** Universidad Nacional Abierta y a Distancia - UNAD
- **Escuela:** ECBTI
- **Curso:** Programación
- **Código:** 213023
- **Actividad:** Fase 5 - Entrega proyecto de software

---

#  Descripción del proyecto

El juego pone al usuario en el rol de un **Cazador de Contraseñas**, donde deberá generar contraseñas seguras para abrir cofres y obtener recompensas.

Cada contraseña válida abrirá un cofre aleatorio que otorgará puntos positivos, mientras que las contraseñas inválidas abrirán un cofre maldito que restará puntos.

El juego fue desarrollado utilizando Programación Orientada a Objetos (POO), manejo de excepciones y generación aleatoria de datos.

---

# 🎮 Características del juego

✅ Generación aleatoria de contraseñas  
✅ Validación automática de reglas de seguridad  
✅ Sistema de puntajes  
✅ Cofres aleatorios  
✅ Manejo de excepciones personalizadas  
✅ Interfaz interactiva en consola  
✅ Juego por rondas  
✅ Código modular y organizado  
✅ Programación Orientada a Objetos  

---

# 🔒 Reglas de las contraseñas

Las contraseñas generadas deben cumplir obligatoriamente las siguientes condiciones:

- Tener mínimo 8 caracteres.
- Contener al menos:
  - Una letra mayúscula.
  - Una letra minúscula.
  - Un número.
  - Un carácter especial.
- No repetir caracteres.
- Generarse completamente de forma aleatoria.

## Caracteres especiales permitidos

```txt
¿¡?=)(/¨*+-%&$#!
```

---

#  Estructura del proyecto

El proyecto está dividido en varias clases para aplicar correctamente Programación Orientada a Objetos.

## Clase `Contrasena`

Se encarga de:

- Generar contraseñas aleatorias.
- Validar las reglas establecidas.
- Comprobar requisitos de seguridad.

---

## Clase `Cofre`

Representa los cofres disponibles dentro del juego.

| Tipo de Cofre | Puntos |
|---|---|
| Común | +10 |
| Raro | +25 |
| Legendario | +50 |
| Maldito | -20 |

---

## Clase `JuegoCazador`

Administra:

- El flujo del juego.
- El puntaje acumulado.
- Las rondas.
- La interacción con el usuario.
- El manejo de errores y excepciones.

---

# ⚠️ Manejo de excepciones

El sistema implementa excepciones personalizadas para mejorar la robustez del programa.

Se controlan errores como:

- Longitudes inválidas.
- Ingreso de datos no numéricos.
- Contraseñas inválidas.
- Opciones incorrectas del menú.
- Entradas inesperadas del usuario.

---

# Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos
- Librería `random`
- Librería `string`
- Manejo de excepciones


---

# ▶️ Cómo ejecutar el proyecto

## 1️⃣ Instalar Python

Descargar Python desde:

https://www.python.org/

---

## 2️⃣ Verificar instalación

Abrir terminal o CMD y ejecutar:

```bash
python --version
```

---

## 3️⃣ Ejecutar el programa

Ubicarse en la carpeta del proyecto y ejecutar:

```bash
python main.py
```

---

#  Funcionamiento del juego

1. El usuario ingresa la longitud deseada de la contraseña.
2. El sistema genera una contraseña aleatoria.
3. La contraseña es validada automáticamente.
4. Si es válida:
   - Se abre un cofre aleatorio.
   - El jugador gana puntos.
5. Si es inválida:
   - Se abre un cofre maldito.
   - El jugador pierde puntos.
6. El usuario puede seguir jugando o salir del juego.

---


#  Objetivos

## Objetivo general

Desarrollar un juego interactivo en Python aplicando Programación Orientada a Objetos, manejo de excepciones y generación aleatoria de contraseñas.

---

## Objetivos específicos

- Aplicar clases, atributos y métodos.
- Implementar herencia y polimorfismo.
- Utilizar manejo de excepciones.
- Crear validaciones de seguridad.
- Desarrollar un sistema de puntajes dinámico.

---

# 💡 Conceptos aplicados

Durante el desarrollo del proyecto se aplicaron conceptos como:

- Clases
- Objetos
- Encapsulamiento
- Herencia
- Polimorfismo
- Métodos
- Atributos
- Excepciones
- Aleatoriedad
- Validación de datos

---


# 📖 Referencias

- Van Rossum, G., & Drake Jr, F. L. (2024). *El tutorial de Python*.
- Python Software Foundation.  
  https://docs.python.org/es/3/

- Rodríguez Guerrero, R., Vanegas, C. A., & Castang Montiel, G. (2020). *Python a su alcance*.


---

# ⭐ Comentarios finales

Este proyecto permitió fortalecer conocimientos relacionados con:

- Desarrollo de software en Python.
- Programación Orientada a Objetos.
- Diseño de aplicaciones robustas.
- Manejo de excepciones.
- Desarrollo de lógica algorítmica.

Además, permitió aplicar soluciones creativas e interactivas para cumplir los requerimientos planteados en la actividad académica.
