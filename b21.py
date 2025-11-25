import tkinter as tk
from tkinter import messagebox, simpledialog
import random

# ---  CONFIGURACIÓN DE COLORES ---
COLORES = {
    'fondo_app':        '#2c3e50',
    'tapete_dealer':    "#000000",
    'tapete_jugador':   "#000000",
    'carta_roja':       '#e74c3c',
    'carta_negra':      'white',
    'texto_blanco':     'white',
    'texto_fichas':     '#f1c40f',
    'boton_verde':      "#27ae60",  # Pedir
    'boton_rojo':       '#c0392b',  # Plantarse
    'boton_naranja':    '#d35400',  # Repartir
    'boton_morado':     '#8e44ad',  # Doblar
    'boton_cyan':       '#1abc9c',  # Dividir
    'boton_azul':       '#2980b9',  # Auxiliares
    'boton_borrar':     '#7f8c8d',  # Gris
    'texto_secundario': "#bdc3c7",
    'borde_activo':     '#f1c40f',  # Borde dorado
    'borde_inactivo':   '#34495e'   # Borde apagado
}

# ---  CONFIGURACIÓN DE FICHAS ---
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

# --- INTERFAZ GRÁFICA (TKINTER) ---

class BlackjackApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gran Casino Python 🇪🇺")
        self.root.geometry("1200x900")
        self.root.minsize(1000, 800) 
        self.root.configure(bg=COLORES['fondo_app'])

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1) 
        self.root.rowconfigure(1, weight=0) 
        self.root.rowconfigure(2, weight=1) 

        self.fichas = 0
        self.apuesta_acumulada = 0 
        self.apuesta_anterior = 0 
        
        self.en_juego = False
        self.mazo = None
        self.mano_dealer = None
        
        self.manos_jugador = [] 
        self.indice_mano_actual = 0 

        self.pedir_monto_inicial()
        self._crear_interfaz()

    def pedir_monto_inicial(self):
        self.root.withdraw()
        cantidad = simpledialog.askinteger("Cajero", "¿Cuántos euros quieres cambiar a fichas?", minvalue=10, maxvalue=1000000)
        
        if cantidad:
            self.fichas = cantidad
        else:
            if self.fichas == 0: self.fichas = 1000 
        
        self.root.deiconify()

    def _crear_interfaz(self):
        # 1. Panel Dealer
        self.frame_dealer = tk.Frame(self.root, bg=COLORES['tapete_dealer'], bd=5, relief="ridge")
        self.frame_dealer.grid(row=0, column=0, sticky="nsew", padx=20, pady=10)
        
        self.contenedor_dealer = tk.Frame(self.frame_dealer, bg=COLORES['tapete_dealer'])
        self.contenedor_dealer.pack(expand=True)

        tk.Label(self.contenedor_dealer, text="Dealer", bg=COLORES['tapete_dealer'], fg=COLORES['texto_blanco'], font=("Arial", 16, "bold")).pack(pady=5)
        self.lbl_puntos_dealer = tk.Label(self.contenedor_dealer, text="Puntos: 0", bg=COLORES['tapete_dealer'], fg=COLORES['texto_blanco'], font=("Arial", 24, "bold"))
        self.lbl_puntos_dealer.pack()
        self.area_cartas_dealer = tk.Frame(self.contenedor_dealer, bg=COLORES['tapete_dealer'])
        self.area_cartas_dealer.pack(pady=15)

        # 2. Panel Info
        self.frame_info = tk.Frame(self.root, bg=COLORES['fondo_app'])
        self.frame_info.grid(row=1, column=0, sticky="ew", padx=20, pady=5)
        
        self.contenedor_info = tk.Frame(self.frame_info, bg=COLORES['fondo_app'])
        self.contenedor_info.pack()

        # Saldo y Apuesta
        self.frame_marcadores = tk.Frame(self.contenedor_info, bg=COLORES['fondo_app'])
        self.frame_marcadores.pack(pady=5)

        self.lbl_fichas = tk.Label(self.frame_marcadores, text=f"Saldo: {self.fichas} €", bg=COLORES['fondo_app'], fg=COLORES['texto_fichas'], font=("Courier", 24, "bold"))
        self.lbl_fichas.pack(side="left", padx=20)

        self.lbl_apuesta_mesa = tk.Label(self.frame_marcadores, text="Apuesta: 0 €", bg=COLORES['fondo_app'], fg=COLORES['texto_blanco'], font=("Courier", 24, "bold"))
        self.lbl_apuesta_mesa.pack(side="left", padx=20)

        # TABLERO DE FICHAS
        self.frame_fichas = tk.Frame(self.contenedor_info, bg=COLORES['fondo_app'])
        self.frame_fichas.pack(pady=10)

        for ficha in FICHAS_INFO:
            tk.Button(self.frame_fichas, text=f"{ficha['label']}", 
                      bg=ficha['color'], fg="white", font=("Arial", 10, "bold"), width=5, height=2,
                      command=lambda v=ficha['valor']: self.sumar_ficha(v)).pack(side="left", padx=3)

        # Botones Pre-Juego
        self.frame_control_apuesta = tk.Frame(self.contenedor_info, bg=COLORES['fondo_app'])
        self.frame_control_apuesta.pack(pady=5)

        self.btn_borrar = tk.Button(self.frame_control_apuesta, text="BORRAR", command=self.borrar_apuesta, bg=COLORES['boton_borrar'], fg="white", font=("Arial", 10, "bold"))
        self.btn_borrar.pack(side="left", padx=5)
        self.btn_repetir = tk.Button(self.frame_control_apuesta, text="REPETIR", command=self.repetir_apuesta, bg=COLORES['boton_azul'], fg="white", font=("Arial", 10, "bold"))
        self.btn_repetir.pack(side="left", padx=5)
        self.btn_duplicar_anterior = tk.Button(self.frame_control_apuesta, text="x2 ANTERIOR", command=self.duplicar_apuesta_anterior, bg=COLORES['boton_azul'], fg="white", font=("Arial", 10, "bold"))
        self.btn_duplicar_anterior.pack(side="left", padx=5)
        self.btn_repartir = tk.Button(self.frame_control_apuesta, text="REPARTIR", command=self.validar_y_repartir, bg=COLORES['boton_naranja'], fg="white", font=("Arial", 14, "bold"), padx=20)
        self.btn_repartir.pack(side="left", padx=20)

        self.lbl_mensaje = tk.Label(self.contenedor_info, text="Selecciona fichas (Mín 10€)", bg=COLORES['fondo_app'], fg=COLORES['texto_secundario'], font=("Arial", 14, "italic"))
        self.lbl_mensaje.pack(pady=5)

        # 3. Panel Jugador
        self.frame_jugador_global = tk.Frame(self.root, bg=COLORES['tapete_jugador'], bd=5, relief="ridge")
        self.frame_jugador_global.grid(row=2, column=0, sticky="nsew", padx=20, pady=10)
        
        self.contenedor_jugador_global = tk.Frame(self.frame_jugador_global, bg=COLORES['tapete_jugador'])
        self.contenedor_jugador_global.pack(expand=True, fill="both")

        # --- ZONA CARTAS (IZQUIERDA) ---
        self.zona_cartas_container = tk.Frame(self.contenedor_jugador_global, bg=COLORES['tapete_jugador'])
        self.zona_cartas_container.pack(side="left", fill="both", expand=True, padx=20)

        self.frame_mano_1 = tk.Frame(self.zona_cartas_container, bg=COLORES['tapete_jugador'], bd=2)
        self.frame_mano_1.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        
        self.lbl_titulo_mano_1 = tk.Label(self.frame_mano_1, text="Tú (Mano 1)", bg=COLORES['tapete_jugador'], fg=COLORES['texto_blanco'], font=("Arial", 14, "bold"))
        self.lbl_titulo_mano_1.pack()
        self.lbl_puntos_mano_1 = tk.Label(self.frame_mano_1, text="0", bg=COLORES['tapete_jugador'], fg=COLORES['texto_blanco'], font=("Arial", 20, "bold"))
        self.lbl_puntos_mano_1.pack()
        self.area_cartas_mano_1 = tk.Frame(self.frame_mano_1, bg=COLORES['tapete_jugador'])
        self.area_cartas_mano_1.pack(pady=10)

        self.frame_mano_2 = tk.Frame(self.zona_cartas_container, bg=COLORES['tapete_jugador'], bd=2)

        self.lbl_titulo_mano_2 = tk.Label(self.frame_mano_2, text="Tú (Mano 2)", bg=COLORES['tapete_jugador'], fg=COLORES['texto_blanco'], font=("Arial", 14, "bold"))
        self.lbl_titulo_mano_2.pack()
        self.lbl_puntos_mano_2 = tk.Label(self.frame_mano_2, text="0", bg=COLORES['tapete_jugador'], fg=COLORES['texto_blanco'], font=("Arial", 20, "bold"))
        self.lbl_puntos_mano_2.pack()
        self.area_cartas_mano_2 = tk.Frame(self.frame_mano_2, bg=COLORES['tapete_jugador'])
        self.area_cartas_mano_2.pack(pady=10)


        # --- ZONA BOTONES (DERECHA) ---
        self.panel_der_jugador = tk.Frame(self.contenedor_jugador_global, bg=COLORES['tapete_jugador'])
        self.panel_der_jugador.pack(side="right", fill="y", padx=30, pady=20)
        self.centro_der = tk.Frame(self.panel_der_jugador, bg=COLORES['tapete_jugador'])
        self.centro_der.pack(expand=True)

        self.btn_pedir = tk.Button(self.centro_der, text="PEDIR", command=self.pedir_carta, state="disabled", bg=COLORES['boton_verde'],fg=COLORES['texto_blanco'], font=("Arial", 12, "bold"), width=15, height=2)
        self.btn_pedir.pack(pady=3) 

        self.btn_doblar = tk.Button(self.centro_der, text="DOBLAR (x2)", command=self.doblar, state="disabled", bg=COLORES['boton_morado'],fg=COLORES['texto_blanco'], font=("Arial", 12, "bold"), width=15, height=2)
        self.btn_doblar.pack(pady=3)

        self.btn_dividir = tk.Button(self.centro_der, text="DIVIDIR", command=self.dividir_mano, state="disabled", bg=COLORES['boton_cyan'],fg=COLORES['texto_blanco'], font=("Arial", 12, "bold"), width=15, height=2)
        self.btn_dividir.pack(pady=3)

        self.btn_plantarse = tk.Button(self.centro_der, text="PLANTARSE", command=self.plantarse, state="disabled", bg=COLORES['boton_rojo'], fg=COLORES['texto_blanco'], font=("Arial", 12, "bold"), width=15, height=2)
        self.btn_plantarse.pack(pady=3)

    # --- LÓGICA DE APUESTAS PRE-JUEGO ---
    def sumar_ficha(self, valor):
        if self.en_juego: return
        if self.fichas >= self.apuesta_acumulada + valor:
            self.apuesta_acumulada += valor
            self.actualizar_marcadores_apuesta()
        else:
            messagebox.showwarning("Saldo insuficiente", "No tienes suficientes fichas.")

    def borrar_apuesta(self):
        if self.en_juego: return
        self.apuesta_acumulada = 0
        self.actualizar_marcadores_apuesta()

    def repetir_apuesta(self):
        if self.en_juego: return
        if self.apuesta_anterior == 0:
            return messagebox.showinfo("Info", "No hay apuesta anterior.")
        if self.fichas >= self.apuesta_anterior:
            self.apuesta_acumulada = self.apuesta_anterior
            self.actualizar_marcadores_apuesta()
        else:
            messagebox.showwarning("Saldo insuficiente", "No tienes fondos.")

    def duplicar_apuesta_anterior(self):
        if self.en_juego: return
        if self.apuesta_anterior == 0:
            return messagebox.showinfo("Info", "No hay apuesta anterior.")
        nueva = self.apuesta_anterior * 2
        if self.fichas >= nueva:
            self.apuesta_acumulada = nueva
            self.actualizar_marcadores_apuesta()
        else:
            messagebox.showwarning("Saldo insuficiente", f"Necesitas {nueva}€.")

    def actualizar_marcadores_apuesta(self):
        self.lbl_apuesta_mesa.config(text=f"Apuesta: {self.apuesta_acumulada} €")
        self.lbl_fichas.config(text=f"Saldo: {self.fichas - self.apuesta_acumulada} €")

    def _renderizar_cartas(self, frame, mano, ocultar_primera=False):
        for widget in frame.winfo_children():
            widget.destroy()
        
        for i, carta in enumerate(mano.cartas):
            c_frame = tk.Frame(frame, bg=frame['bg'])
            c_frame.pack(side="left", padx=5)

            if ocultar_primera and i == 0:
                tk.Label(c_frame, text="🂠", bg=frame['bg'], fg=COLORES['texto_blanco'], font=("Helvetica", 70)).pack()
                tk.Label(c_frame, text="?", bg=frame['bg'], fg=COLORES['texto_blanco'], font=("Arial", 14, "bold")).pack()
            else:
                tk.Label(c_frame, text=carta.simbolo, bg=frame['bg'], fg=carta.get_color(), font=("Helvetica", 70)).pack()
                tk.Label(c_frame, text=carta.valor_real, bg=frame['bg'], fg=COLORES['texto_blanco'], font=("Arial", 14, "bold")).pack()

    # --- INICIO DE RONDA ---
    def validar_y_repartir(self):
        monto = self.apuesta_acumulada
        if monto < 10: return messagebox.showerror("Error", "Mínimo 10€.")
        if monto > self.fichas: return messagebox.showerror("Error", "Saldo insuficiente.")
        self.iniciar_ronda(monto)

    def iniciar_ronda(self, monto):
        self.fichas -= monto
        self.apuesta_anterior = monto 
        self.lbl_fichas.config(text=f"Saldo: {self.fichas} €")
        
        self.en_juego = True
        self.lbl_mensaje.config(text=f"¡Juego activo! Apuesta total: {monto} €", fg=COLORES['texto_blanco'])
        
        # Desactivar controles apuesta
        for btn in [self.btn_repartir, self.btn_borrar, self.btn_repetir, self.btn_duplicar_anterior]:
            btn.config(state="disabled")
        
        # Inicializar Mazo y Manos
        self.mazo = Mazo()
        self.mano_dealer = Mano(0)
        
        primera_mano = Mano(monto)
        self.manos_jugador = [primera_mano]
        self.indice_mano_actual = 0

        # Repartir
        primera_mano.agregar_carta(self.mazo.sacar_carta())
        self.mano_dealer.agregar_carta(self.mazo.sacar_carta())
        primera_mano.agregar_carta(self.mazo.sacar_carta())
        self.mano_dealer.agregar_carta(self.mazo.sacar_carta())
        
        # Limpiar UI de Split anterior si hubo
        self.frame_mano_2.pack_forget()
        self.frame_mano_1.config(highlightthickness=0)
        self.lbl_titulo_mano_1.config(text="Tú") # Etiqueta original

        # Verificar Blackjack Natural
        pts_jug = primera_mano.calcular_puntuacion()
        if pts_jug == 21:
            self.actualizar_pantalla_completa(ocultar_dealer=False)
            self.root.update()
            if self.mano_dealer.calcular_puntuacion() == 21:
                self.finalizar_juego_blackjack("EMPATE")
            else:
                self.finalizar_juego_blackjack("BJ_NATURAL")
        else:
            self.habilitar_botones_juego()
            self.actualizar_pantalla_completa(ocultar_dealer=True)

    def habilitar_botones_juego(self):
        mano = self.manos_jugador[self.indice_mano_actual]
        
        self.btn_pedir.config(state="normal")
        self.btn_plantarse.config(state="normal")
        
        # Doblar: Solo con 2 cartas y saldo suficiente
        if len(mano.cartas) == 2 and self.fichas >= mano.apuesta:
            self.btn_doblar.config(state="normal")
        else:
            self.btn_doblar.config(state="disabled")

        # Dividir: Solo con 2 cartas iguales y saldo suficiente
        c1 = mano.cartas[0]
        c2 = mano.cartas[1]
        if len(mano.cartas) == 2 and c1.get_valor_numerico() == c2.get_valor_numerico() and self.fichas >= mano.apuesta:
            self.btn_dividir.config(state="normal")
        else:
            self.btn_dividir.config(state="disabled")

    def actualizar_pantalla_completa(self, ocultar_dealer=True):
        self._renderizar_cartas(self.area_cartas_dealer, self.mano_dealer, ocultar_primera=ocultar_dealer)
        if ocultar_dealer:
             if len(self.mano_dealer.cartas) > 1:
                self.lbl_puntos_dealer.config(text=f"Puntos: {self.mano_dealer.cartas[1].get_valor_numerico()}")
        else:
            self.lbl_puntos_dealer.config(text=f"Puntos: {self.mano_dealer.calcular_puntuacion()}")

        m1 = self.manos_jugador[0]
        self._renderizar_cartas(self.area_cartas_mano_1, m1)
        self.lbl_puntos_mano_1.config(text=f"{m1.calcular_puntuacion()}")
        
        if len(self.manos_jugador) > 1:
            self.frame_mano_2.pack(side="left", fill="both", expand=True, padx=5, pady=5)
            self.lbl_titulo_mano_1.config(text="Mano 1")
            
            m2 = self.manos_jugador[1]
            self._renderizar_cartas(self.area_cartas_mano_2, m2)
            self.lbl_puntos_mano_2.config(text=f"{m2.calcular_puntuacion()}")

            if self.indice_mano_actual == 0:
                self.frame_mano_1.config(highlightbackground=COLORES['borde_activo'], highlightthickness=3)
                self.frame_mano_2.config(highlightbackground=COLORES['borde_inactivo'], highlightthickness=1)
            else:
                self.frame_mano_1.config(highlightbackground=COLORES['borde_inactivo'], highlightthickness=1)
                self.frame_mano_2.config(highlightbackground=COLORES['borde_activo'], highlightthickness=3)
        else:
            self.frame_mano_1.config(highlightthickness=0)

    # --- ACCIONES JUEGO ---
    def pedir_carta(self):
        mano = self.manos_jugador[self.indice_mano_actual]
        mano.agregar_carta(self.mazo.sacar_carta())
        
        # Bloquear opciones especiales tras pedir
        self.btn_doblar.config(state="disabled") 
        self.btn_dividir.config(state="disabled") 

        self.actualizar_pantalla_completa(ocultar_dealer=True)
        
        if mano.calcular_puntuacion() > 21:
            mano.estado = "BUST"
            # OJO: Aquí hemos quitado el messagebox "Te pasaste"
            self.pasar_turno_o_finalizar()

    def doblar(self):
        # 1. BLOQUEO TOTAL DE BOTONES
        self.btn_pedir.config(state="disabled")
        self.btn_plantarse.config(state="disabled")
        self.btn_doblar.config(state="disabled")
        self.btn_dividir.config(state="disabled")

        mano = self.manos_jugador[self.indice_mano_actual]
        coste = mano.apuesta
        
        self.fichas -= coste
        mano.apuesta += coste
        self.lbl_fichas.config(text=f"Saldo: {self.fichas} €")
        
        mano.agregar_carta(self.mazo.sacar_carta())
        self.actualizar_pantalla_completa(ocultar_dealer=True)
        self.root.update() 
        
        if mano.calcular_puntuacion() > 21:
            mano.estado = "BUST"
            # OJO: Sin mensaje aquí tampoco
        else:
            mano.estado = "PLANTADO"
        
        # 2. Pasamos turno con un pequeño delay para que se vea la carta
        self.root.after(500, self.pasar_turno_o_finalizar)

    def dividir_mano(self):
        mano_original = self.manos_jugador[self.indice_mano_actual]
        carta_split = mano_original.cartas.pop() 
        
        coste = mano_original.apuesta
        self.fichas -= coste
        self.lbl_fichas.config(text=f"Saldo: {self.fichas} €")
        self.lbl_mensaje.config(text="¡Cartas divididas!", fg=COLORES['boton_cyan'])

        nueva_mano = Mano(coste)
        nueva_mano.agregar_carta(carta_split)
        nueva_mano.es_split = True
        mano_original.es_split = True
        
        self.manos_jugador.append(nueva_mano)
        
        mano_original.agregar_carta(self.mazo.sacar_carta())
        nueva_mano.agregar_carta(self.mazo.sacar_carta())
        
        self.actualizar_pantalla_completa(ocultar_dealer=True)
        self.habilitar_botones_juego()

    def plantarse(self):
        self.manos_jugador[self.indice_mano_actual].estado = "PLANTADO"
        self.pasar_turno_o_finalizar()

    def pasar_turno_o_finalizar(self):
        if self.indice_mano_actual == 0 and len(self.manos_jugador) > 1:
            self.indice_mano_actual = 1
            self.habilitar_botones_juego()
            self.actualizar_pantalla_completa(ocultar_dealer=True)
        else:
            self.jugar_dealer()

    def jugar_dealer(self):
        # Bloqueo seguridad
        self.btn_pedir.config(state="disabled")
        self.btn_plantarse.config(state="disabled")
        self.btn_doblar.config(state="disabled")
        self.btn_dividir.config(state="disabled")

        todas_bust = True
        for m in self.manos_jugador:
            if m.estado != "BUST":
                todas_bust = False
                break
        
        self.actualizar_pantalla_completa(ocultar_dealer=False)
        self.root.update()
        
        if not todas_bust:
            while self.mano_dealer.calcular_puntuacion() < 17:
                self.root.after(1000)
                self.mano_dealer.agregar_carta(self.mazo.sacar_carta())
                self.actualizar_pantalla_completa(ocultar_dealer=False)
                self.root.update()
        
        self.resolver_pagos()

    def resolver_pagos(self):
        puntos_dealer = self.mano_dealer.calcular_puntuacion()
        texto_resultado = ""
        es_split = len(self.manos_jugador) > 1

        for i, mano in enumerate(self.manos_jugador):
            pts = mano.calcular_puntuacion()
            res = ""
            
            # Cálculo de resultado individual
            if mano.estado == "BUST":
                res = "Te has pasado."
            elif puntos_dealer > 21:
                res = f"GANASTE (Dealer se pasó). +{mano.apuesta * 2}€"
                self.fichas += mano.apuesta * 2
            elif pts > puntos_dealer:
                res = f"¡GANASTE! +{mano.apuesta * 2}€"
                self.fichas += mano.apuesta * 2
            elif pts < puntos_dealer:
                res = "La casa gana."
            else:
                res = "EMPATE (Recuperas apuesta)."
                self.fichas += mano.apuesta
            
            # Formateo de mensaje
            if es_split:
                texto_resultado += f"Mano {i+1}: {res}\n"
            else:
                texto_resultado += f"{res}\n"

        self.lbl_mensaje.config(text="Ronda finalizada", fg=COLORES['texto_blanco'])
        self.lbl_fichas.config(text=f"Saldo: {self.fichas} €")
        
        # ÚNICO POP-UP AL FINAL
        messagebox.showinfo("Resultado Final", texto_resultado)
        self.reset_ui()

    def finalizar_juego_blackjack(self, tipo):
        m = self.manos_jugador[0]
        if tipo == "BJ_NATURAL":
            ganancia = int(m.apuesta * 2.5) 
            self.fichas += ganancia
            messagebox.showinfo("BLACKJACK", f"¡Blackjack Natural! Ganaste {ganancia - m.apuesta}€")
        else:
            self.fichas += m.apuesta
            messagebox.showinfo("EMPATE", "Empate de Blackjacks.")
        
        self.lbl_fichas.config(text=f"Saldo: {self.fichas} €")
        self.reset_ui()

    def reset_ui(self):
        self.en_juego = False
        self.apuesta_acumulada = 0
        self.lbl_apuesta_mesa.config(text="Apuesta: 0 €")
        
        self.btn_repartir.config(state="normal")
        self.btn_borrar.config(state="normal")
        self.btn_repetir.config(state="normal")
        self.btn_duplicar_anterior.config(state="normal")
        
        self.btn_pedir.config(state="disabled")
        self.btn_plantarse.config(state="disabled")
        self.btn_doblar.config(state="disabled")
        self.btn_dividir.config(state="disabled")

        if self.fichas <= 0:
            if messagebox.askyesno("Bancarrota", "¿Comprar más fichas?"):
                self.pedir_monto_inicial()
                self.lbl_fichas.config(text=f"Saldo: {self.fichas} €")
            else:
                self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = BlackjackApp(root)
    root.mainloop()