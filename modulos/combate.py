def crear_monstruo(tipo: str) -> dict:
    bestiario={"cuervo_sombrio": {"vida": 40, "ataque": [6, 12], "debilidad": "linterna", "huida": 50},
           "espectro": {"vida": 55, "ataque": [8, 16], "debilidad": "vela_negra", "huida": 35},
           "doctor_plaga": {"vida": 75, "ataque": [12, 20], "debilidad": "amuleto", "huida": 20},
           "dama_del_velo": {"vida": 95, "ataque": [15, 25], "debilidad": "bisturi", "huida": 10}}
    criatura = {}
    if tipo in bestiario:
        criatura = bestiario[tipo]
    else:
        criatura= bestiario["cuervo_sombrio"]
    return criatura