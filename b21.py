import tkinter as tk
from tkinter import messagebox, simpledialog
import random

# --- CONFIGURACIÓN DE COLORES ---
COLORES = {
    'fondo_app':        '#2c3e50',
    'tapete_dealer':    "#000000",
    'tapete_jugador':   "#000000",
    'carta_roja':       '#e74c3c',
    'carta_negra':      'white',
    'texto_blanco':     'white',
    'texto_fichas':     '#f1c40f',
    'boton_verde':      "#27ae60",
    'boton_rojo':       '#c0392b',
    'boton_naranja':    '#d35400',
    'boton_morado':     '#8e44ad',
    'boton_cyan':       '#1abc9c',
    'boton_azul':       '#2980b9',
    'boton_borrar':     '#7f8c8d',
    'texto_secundario': "#bdc3c7",
    'borde_activo':     '#f1c40f',
    'borde_inactivo':   '#34495e'
}

# --- CONFIGURACIÓN DE FICHAS ---
FICHAS_INFO = [
    {"valor": 5,    "label": "5",    "color": "#e74c3c"}, 
    {"valor": 10,   "label": "10",   "color": "#3498db"}, 
    {"valor": 25,   "label": "25",   "color": "#2ecc71"}, 
    {"valor": 50,   "label": "50",   "color": "#9b59b6"}, 
    {"valor": 100,  "label": "100",  "color": "#34495e"}, 
    {"valor": 200,  "label": "200",  "color": "#e67e22"}, 
    {"valor": 500,  "label": "500",  "color": "#16a085"}, 
    {"valor": 1000, "label": "1K",   "color": "#f1c40f"}, 
    {"valor": 2500, "label": "2.5K", "color": "#e84393"}, 
    {"valor": 5000, "label": "5K",   "color": "#8e44ad"}  
]

SIMBOLOS_CARTAS = {
    'Picas': '🂡🂢🂣🂤🂥🂦🂧🂨🂩🂪🂫🂭🂮',
    'Corazones': '🂱🂲🂳🂴🂵🂶🂷🂸🂹🂺🂻🂽🂾',
    'Diamantes': '🃁🃂🃃🃄🃅🃆🃇🃈🃉🃊🃋🃍🃎',
    'Tréboles': '🃑🃒🃓🃔🃕🃖🃗🃘🃙🃚🃛🃝🃞'
}

VALORES_REALES = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']

# --- LÓGICA DEL JUEGO (CLASES) ---

class Carta:
    def __init__(self, palo, valor_idx):
        self.palo = palo
        self.valor_idx = valor_idx 
        self.simbolo = SIMBOLOS_CARTAS[palo][valor_idx]
        self.valor_real = VALORES_REALES[valor_idx]
        
    def get_valor_numerico(self):
        if self.valor_real in ['J', 'Q', 'K']:
            return 10
        elif self.valor_real == 'A':
            return 11
        else:
            return int(self.valor_real)

    def get_color(self):
        if self.palo in ['Corazones', 'Diamantes']:
            return COLORES['carta_roja']
        else:
            return COLORES['carta_negra']

class Mazo:
    def __init__(self):
        self.cartas = []
        palos = ['Picas', 'Corazones', 'Diamantes', 'Tréboles']
        for palo in palos:
            for i in range(13):
                self.cartas.append(Carta(palo, i))
        random.shuffle(self.cartas)

    def sacar_carta(self):
        return self.cartas.pop() if self.cartas else None

class Mano:
    def __init__(self, apuesta_inicial):
        self.cartas = []
        self.apuesta = apuesta_inicial
        self.estado = "JUGANDO" 
        self.es_split = False

    def agregar_carta(self, carta):
        self.cartas.append(carta)

    def calcular_puntuacion(self):
        puntuacion = 0
        ases = 0
        for carta in self.cartas:
            valor = carta.get_valor_numerico()
            puntuacion += valor
            if carta.valor_real == 'A':
                ases += 1
        while puntuacion > 21 and ases > 0:
            puntuacion -= 10
            ases -= 1
        return puntuacion