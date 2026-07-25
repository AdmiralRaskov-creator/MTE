# Simulación: 2 personas, 3 caminos, tiempo medio hasta la extinción

Dos personas independientes (no forman equipo) deben elegir, cada una, uno
de tres caminos: **desierto**, **lago** o **bosque frutal**. Cada camino
tiene variables accesorias generadas al azar (clima, recursos disponibles,
peligros...) que determinan la probabilidad de que la persona gane o pierda
"recurso vital" (energía) en cada paso.

El programa modela el recurso vital de cada persona como un paseo aleatorio
(cadena de nacimiento y muerte) con un estado absorbente en 0 ("extinción")
y calcula el **tiempo medio hasta la extinción** de dos formas:

- **Analítica**: fórmula clásica de la ruina del jugador.
- **Monte Carlo**: simulando miles de recorridos independientes.

## Uso

```bash
python3 simulacion.py                          # todo aleatorio
python3 simulacion.py --seed 42                 # reproducible
python3 simulacion.py --p1-camino lago --p2-camino bosque --p1-recurso 8 --p2-recurso 12
python3 simulacion.py --n 20000 --max-pasos 20000
```

Parámetros disponibles: `--p1-camino`, `--p2-camino` (`desierto`, `lago`,
`bosque`), `--p1-recurso`, `--p2-recurso` (recurso vital inicial),
`--n` (repeticiones de Monte Carlo), `--max-pasos` (tope de pasos por
recorrido) y `--seed` (semilla para reproducibilidad).

## Notas sobre el modelo

- Si la deriva del camino (`p_subir - p_bajar`) es negativa, la extinción es
  segura y el tiempo medio es finito: `E[T] = recurso_inicial / (p_bajar - p_subir)`.
- Si la deriva es cero o positiva, la extinción no está garantizada (o su
  probabilidad es `< 1`), por lo que el tiempo medio incondicional es
  infinito. En ese caso el programa también reporta el promedio condicional
  observado en Monte Carlo entre las corridas que sí llegaron a extinguirse.
