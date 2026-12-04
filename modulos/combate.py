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

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    from random import randint
    damage=0
    critico=False
    if monstruo["debilidad"] in jugador["inventario"]:
        damage = +10
        critico=True
    if dados_manuales is not None:
        damage += dados_manuales
    else:
        dado1=randint(1, 6)
        dado2=randint(1, 6)
        damage += dado1 + dado2
    resultado = (damage, critico)
    return resultado