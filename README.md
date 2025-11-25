<div align="center">

# 🎰 Gran Casino Python: Blackjack

Una recreación elegante y completa del clásico juego de cartas, construida 100% en Python.

> "El objetivo no es solo sumar 21, es saber cuándo plantarse."

</div>

## 📋 Descripción

Este proyecto es una implementación completa del juego Blackjack (21) utilizando la librería estándar de Python `tkinter` para la interfaz gráfica.

A diferencia de los juegos de terminal básicos, esta aplicación ofrece una experiencia visual completa con un sistema de apuestas, gestión de fichas, y renderizado de cartas utilizando caracteres Unicode, todo envuelto en un diseño moderno "Dark Mode".

### ✨ Características Principales

- 🎮 <b>GUI Completa:</b> Interfaz gráfica robusta sin dependencias externas pesadas.

- 💰 <b>Sistema de Economía:</b> Gestión de bankroll, apuestas con fichas de diferentes valores y pagos reales (3:2 para Blackjack).

- 🧠 <b>Lógica de Dealer:</b> El crupier sigue las reglas estándar de casino (pide carta hasta llegar a 17).

- ⚡ <b>Movimientos Avanzados:</b>

  - <b>Pedir (Hit):</b> Solicitar carta extra.

  - <b>Plantarse (Stand):</b> Mantener la mano actual.

  - <b>Doblar (Double Down):</b> Doblar la apuesta y recibir una única carta más.

  - <b>Dividir (Split):</b> Separar pares en dos manos independientes.

- 🎨 <b>Diseño UI:</b> Paleta de colores personalizada y tipografía clara.

## 🛠️ Tecnologías

- Lenguaje: Python 3

- Interfaz Gráfica: Tkinter (Biblioteca estándar)

- Lógica: Programación Orientada a Objetos (Clases para Mazo, Mano, Carta y App).

## 🚀 Instalación y Uso

Sigue estos pasos para ejecutar el juego en tu ordenador:

- Clonar el repositorio:

```
git clone [https://github.com/Ixo22/Blackjack-Python.git](https://github.com/Ixo22/Blackjack-Python.git)
cd Blackjack-Python
```

- Ejecutar el juego:
No es necesario instalar librerías externas (pip install...), ya que Tkinter viene con Python.
```
python b21.py
```

## 🕹️ Cómo Jugar

- Haz tu apuesta: Usa las fichas de colores en la parte superior para seleccionar cuánto quieres jugar.

- Repartir: Pulsa el botón REPARTIR para iniciar la ronda.

- Tu Turno: Usa los botones de la derecha para tomar decisiones basándote en tus cartas y la carta visible del Dealer.

- Ganar:

  - Si tienes 21 con las dos primeras cartas: ¡Blackjack! (Paga 3 a 2).

  - Si tienes más puntuación que el dealer sin pasarte de 21: Ganas.

  - Si el dealer se pasa de 21: Ganas.



<br>


> Hecho con 🐍 y mucho ☕
