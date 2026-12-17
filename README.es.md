<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1070" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1070" width="120"></p>

# ARA 1070 — Monitor de Carreteras

**Indicadores y alertas de tramos viales, franja a franja — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1070/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1070 monitorea tramos viales a partir de indicadores que aportas: cada tramo tiene rango de km, flujo y capacidad (vehículos/hora), nota del pavimento (0–100), número de incidentes, velocidad media y límite de velocidad. Calcula la saturación (flujo / capacidad), clasifica cada tramo como libre, lento, congestionado o crítico según la saturación y la velocidad, genera alertas de congestión, pavimento en mal estado, incidentes y velocidad muy baja con severidades, y resume km totales, saturación media ponderada por km, peor tramo y alertas por severidad.

- Franjas viales clicables (flujo, pavimento, incidentes) + panel de alertas
- Gráfico de saturación con umbrales de estado, generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo sin conexión determinística

## Interfaz

![ARA 1070](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1070 demo
./bin/ara1070 monitor exemplo/trechos.json
./bin/ara1070 grafico assets/grafico.svg
./bin/ara1070 serve   # http://127.0.0.1:10700
./bin/ara1070 demo --lang es   # en | pt | es
make check
```

## Demo determinística

Datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión:

```text
ARA 1070 — Monitor de Carreteras (demo, 2026-12-17)
- North Gate             km     0-18    sat 0.56  libre         92/100 km/h  pav 88  inc 0
- River Bridge           km    18-34    sat 0.76  lento         68/80 km/h  pav 76  inc 1
- Central Interchange    km    34-47    sat 1.08  crítico       34/80 km/h  pav 58  inc 3
- Hill Climb             km    47-72    sat 0.81  congestionado 41/90 km/h  pav 44  inc 2
- Coastal Straight       km    72-105   sat 0.50  libre         98/110 km/h  pav 92  inc 0
- Port Access            km   105-121   sat 1.20  crítico       16/60 km/h  pav 35  inc 6
6 tramos · 121.0 km · saturación media ponderada 0.7626 · peor: Port Access (1.1964) · alertas low=1, medium=4, high=6, critical=1
```

## Ejemplo de entrada

Mira [`exemplo/trechos.json`](exemplo/trechos.json) — los mismos tramos ficticios de la demo:

```json
{"segments": [{"name": "North Gate", "km_start": 0, "km_end": 18, "flow_vph": 1800,
  "capacity_vph": 3200, "pavement_score": 88, "incidents": 0,
  "avg_speed_kmh": 92, "speed_limit_kmh": 100}]}
```

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1070","porta":10700}` |
| GET | `/api/demo` | monitoreo de la demo determinística |
| POST | `/api/monitor` | analizar `{"segments":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:10700`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es un monitor local de los indicadores que aportas, con datos ficticios en la demo. **No** sustituye al organismo vial, la Policía Federal de Carreteras (PRF), las concesionarias ni los datos oficiales de tráfico, y no busca tráfico en vivo. En una emergencia, usa los canales oficiales.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
