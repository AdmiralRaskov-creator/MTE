"""
Simulacion: dos personas independientes (no forman equipo) eligen, cada una,
uno de tres caminos posibles. Cada camino tiene variables accesorias
generadas al azar (clima, recursos, peligros...) que determinan la
probabilidad de que la persona gane o pierda "recurso vital" en cada paso.
El programa calcula el tiempo medio hasta la extincion (agotamiento total
del recurso vital) de cada persona, tanto de forma analitica (formula de
paseo aleatorio / ruina del jugador) como por simulacion de Monte Carlo.
"""

import argparse
import random
import statistics
from dataclasses import dataclass, field


# ---------------------------------------------------------------------------
# Caminos
# ---------------------------------------------------------------------------

@dataclass
class Camino:
    nombre: str
    p_up: float     # probabilidad de ganar recurso en un paso
    p_down: float   # probabilidad de perder recurso en un paso
    accesorios: dict = field(default_factory=dict)

    @property
    def p_stay(self):
        return 1.0 - self.p_up - self.p_down

    @property
    def deriva(self):
        """Deriva neta del recurso por paso (p_up - p_down)."""
        return self.p_up - self.p_down


def generar_caminos(rng):
    """Genera los 3 caminos con sus variables accesorias al azar.

    Los rangos de p_up/p_down son distintos por camino para reflejar su
    naturaleza (el desierto es hostil, el bosque es generoso, el lago es
    intermedio), pero el valor concreto de cada partida es aleatorio.
    """
    desierto = Camino(
        nombre="Desierto",
        p_up=rng.uniform(0.10, 0.25),
        p_down=rng.uniform(0.30, 0.55),
        accesorios={
            "temperatura_C": round(rng.uniform(38, 48), 1),
            "oasis_disponible": rng.random() < 0.30,
            "tormenta_de_arena": rng.random() < 0.20,
        },
    )
    lago = Camino(
        nombre="Lago",
        p_up=rng.uniform(0.30, 0.45),
        p_down=rng.uniform(0.15, 0.30),
        accesorios={
            "peces_abundantes": rng.random() < 0.60,
            "profundidad_m": round(rng.uniform(1, 15), 1),
            "corriente_fuerte": rng.random() < 0.25,
        },
    )
    bosque = Camino(
        nombre="Bosque frutal",
        p_up=rng.uniform(0.40, 0.60),
        p_down=rng.uniform(0.05, 0.20),
        accesorios={
            "frutas_maduras": rng.random() < 0.70,
            "depredadores": rng.random() < 0.35,
            "densidad_vegetal": round(rng.uniform(0.3, 1.0), 2),
        },
    )
    return {"desierto": desierto, "lago": lago, "bosque": bosque}


# ---------------------------------------------------------------------------
# Personas
# ---------------------------------------------------------------------------

@dataclass
class Persona:
    nombre: str
    camino: Camino
    recurso_inicial: int


# ---------------------------------------------------------------------------
# Tiempo medio hasta la extincion: formula analitica
# ---------------------------------------------------------------------------

def tiempo_medio_extincion_analitico(camino, recurso_inicial):
    """Tiempo medio hasta la extincion via formula de ruina del jugador.

    Para un paseo aleatorio con estado absorbente en 0, probabilidad p_up de
    subir, p_down de bajar (y 1-p_up-p_down de quedarse igual), se cumple:

      - si p_down > p_up: la extincion es segura y
            E[T] = recurso_inicial / (p_down - p_up)
      - si p_down == p_up: la extincion sigue siendo segura, pero E[T] = inf
      - si p_down < p_up: la extincion no esta garantizada
            P(extincion) = (p_down / p_up) ** recurso_inicial
            y, al no ser segura, E[T] (incondicional) tambien es infinito.

    Devuelve (tiempo_medio, probabilidad_extincion).
    """
    p, q, i = camino.p_up, camino.p_down, recurso_inicial
    if q > p:
        return i / (q - p), 1.0
    if q == p:
        return float("inf"), 1.0
    return float("inf"), (q / p) ** i


# ---------------------------------------------------------------------------
# Tiempo medio hasta la extincion: simulacion de Monte Carlo
# ---------------------------------------------------------------------------

def simular_un_recorrido(camino, recurso_inicial, max_pasos, rng):
    recurso = recurso_inicial
    pasos = 0
    while recurso > 0 and pasos < max_pasos:
        r = rng.random()
        if r < camino.p_up:
            recurso += 1
        elif r < camino.p_up + camino.p_down:
            recurso -= 1
        pasos += 1
    return pasos if recurso <= 0 else None  # None = no se extinguio (censurado)


def tiempo_medio_extincion_montecarlo(camino, recurso_inicial, n_repeticiones, max_pasos, rng):
    tiempos = []
    censuras = 0
    for _ in range(n_repeticiones):
        t = simular_un_recorrido(camino, recurso_inicial, max_pasos, rng)
        if t is None:
            censuras += 1
        else:
            tiempos.append(t)
    media = statistics.mean(tiempos) if tiempos else float("inf")
    prob_extincion = 1 - censuras / n_repeticiones
    return media, prob_extincion


# ---------------------------------------------------------------------------
# Informe
# ---------------------------------------------------------------------------

def formatear_numero(x):
    return "infinito" if x == float("inf") else f"{x:,.2f}"


def calcular_y_mostrar(persona, n_repeticiones, max_pasos, rng):
    c = persona.camino
    t_analitico, p_analitico = tiempo_medio_extincion_analitico(c, persona.recurso_inicial)
    t_mc, p_mc = tiempo_medio_extincion_montecarlo(
        c, persona.recurso_inicial, n_repeticiones, max_pasos, rng
    )

    print(f"\n=== {persona.nombre} ===")
    print(f"Camino elegido : {c.nombre}")
    print(f"Recurso inicial: {persona.recurso_inicial}")
    print(f"Variables accesorias del camino: {c.accesorios}")
    print(f"p_subir={c.p_up:.3f}  p_bajar={c.p_down:.3f}  p_quedarse={c.p_stay:.3f}  deriva={c.deriva:+.3f}")
    print(f"Tiempo medio hasta la extincion (analitico) : {formatear_numero(t_analitico)} pasos "
          f"(prob. extincion = {p_analitico:.3f})")
    etiqueta_mc = "Monte Carlo" if p_mc >= 0.999 else "Monte Carlo, condicional a extincion"
    print(f"Tiempo medio hasta la extincion ({etiqueta_mc}): {formatear_numero(t_mc)} pasos "
          f"(prob. extincion en {max_pasos} pasos = {p_mc:.3f}, n={n_repeticiones})")
    if p_mc < 0.999:
        print("  Nota: como la extincion no es segura (deriva >= 0), el tiempo medio real es "
              "infinito; el valor de Monte Carlo de arriba es solo el promedio entre las "
              "corridas que sí llegaron a extinguirse dentro del limite de pasos.")

    return {
        "persona": persona.nombre,
        "camino": c.nombre,
        "accesorios": c.accesorios,
        "recurso_inicial": persona.recurso_inicial,
        "tiempo_medio_analitico": t_analitico,
        "prob_extincion_analitico": p_analitico,
        "tiempo_medio_montecarlo": t_mc,
        "prob_extincion_montecarlo": p_mc,
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def elegir_camino(nombre_persona, camino_forzado, caminos, rng):
    if camino_forzado:
        return caminos[camino_forzado]
    return caminos[rng.choice(list(caminos.keys()))]


def main():
    parser = argparse.ArgumentParser(
        description="Simulacion de 2 personas independientes que eligen entre 3 caminos "
                     "(desierto, lago, bosque frutal) y calculo del tiempo medio hasta la extincion."
    )
    parser.add_argument("--p1-camino", choices=["desierto", "lago", "bosque"], default=None,
                         help="Camino elegido por la persona 1 (por defecto: aleatorio)")
    parser.add_argument("--p2-camino", choices=["desierto", "lago", "bosque"], default=None,
                         help="Camino elegido por la persona 2 (por defecto: aleatorio)")
    parser.add_argument("--p1-recurso", type=int, default=None,
                         help="Recurso vital inicial de la persona 1 (por defecto: aleatorio 6-12)")
    parser.add_argument("--p2-recurso", type=int, default=None,
                         help="Recurso vital inicial de la persona 2 (por defecto: aleatorio 6-12)")
    parser.add_argument("--n", type=int, default=5000, help="Repeticiones de Monte Carlo por persona")
    parser.add_argument("--max-pasos", type=int, default=5000, help="Tope de pasos por recorrido simulado")
    parser.add_argument("--seed", type=int, default=None, help="Semilla para reproducibilidad")
    args = parser.parse_args()

    rng = random.Random(args.seed)

    caminos = generar_caminos(rng)

    print("Caminos generados para esta simulacion:")
    for c in caminos.values():
        print(f"  - {c.nombre}: p_subir={c.p_up:.3f} p_bajar={c.p_down:.3f} "
              f"deriva={c.deriva:+.3f}  accesorios={c.accesorios}")

    persona1 = Persona(
        nombre="Persona 1",
        camino=elegir_camino("Persona 1", args.p1_camino, caminos, rng),
        recurso_inicial=args.p1_recurso if args.p1_recurso is not None else rng.randint(6, 12),
    )
    persona2 = Persona(
        nombre="Persona 2",
        camino=elegir_camino("Persona 2", args.p2_camino, caminos, rng),
        recurso_inicial=args.p2_recurso if args.p2_recurso is not None else rng.randint(6, 12),
    )

    # Las dos personas son independientes: cada una calcula su propio
    # tiempo medio hasta la extincion, sin compartir informacion.
    calcular_y_mostrar(persona1, args.n, args.max_pasos, rng)
    calcular_y_mostrar(persona2, args.n, args.max_pasos, rng)


if __name__ == "__main__":
    main()
