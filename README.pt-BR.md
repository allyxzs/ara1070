<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1070" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1070" width="120"></p>

# ARA 1070 — Monitor de Estradas

**Indicadores e alertas de trechos rodoviários, faixa a faixa — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1070/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1070 acompanha trechos rodoviários a partir de indicadores que você fornece: cada trecho tem faixa de km, fluxo e capacidade (veículos/hora), nota do pavimento (0–100), número de incidentes, velocidade média e limite de velocidade. Ele calcula a saturação (fluxo / capacidade), classifica cada trecho como livre, lento, congestionado ou crítico a partir da saturação e da velocidade, gera alertas de congestionamento, pavimento ruim, incidentes e velocidade muito baixa com severidades, e resume km totais, saturação média ponderada por km, pior trecho e alertas por severidade.

- Faixas rodoviárias clicáveis (fluxo, pavimento, incidentes) + painel de alertas
- Gráfico de saturação com limiares de status, gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística

## Interface

![ARA 1070](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1070 demo
./bin/ara1070 monitor exemplo/trechos.json
./bin/ara1070 grafico assets/grafico.svg
./bin/ara1070 serve   # http://127.0.0.1:10700
./bin/ara1070 demo --lang pt   # en | pt | es
make check
```

## Demo determinística

Dados fictícios e fixos (data de referência 2026-12-17), totalmente offline:

```text
ARA 1070 — Monitor de Estradas (demo, 2026-12-17)
- North Gate             km     0-18    sat 0.56  livre         92/100 km/h  pav 88  inc 0
- River Bridge           km    18-34    sat 0.76  lento         68/80 km/h  pav 76  inc 1
- Central Interchange    km    34-47    sat 1.08  crítico       34/80 km/h  pav 58  inc 3
- Hill Climb             km    47-72    sat 0.81  congestionado 41/90 km/h  pav 44  inc 2
- Coastal Straight       km    72-105   sat 0.50  livre         98/110 km/h  pav 92  inc 0
- Port Access            km   105-121   sat 1.20  crítico       16/60 km/h  pav 35  inc 6
6 trechos · 121.0 km · saturação média ponderada 0.7626 · pior: Port Access (1.1964) · alertas low=1, medium=4, high=6, critical=1
```

## Exemplo de entrada

Veja [`exemplo/trechos.json`](exemplo/trechos.json) — os mesmos trechos fictícios da demo:

```json
{"segments": [{"name": "North Gate", "km_start": 0, "km_end": 18, "flow_vph": 1800,
  "capacity_vph": 3200, "pavement_score": 88, "incidents": 0,
  "avg_speed_kmh": 92, "speed_limit_kmh": 100}]}
```

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1070","porta":10700}` |
| GET | `/api/demo` | monitoramento da demo determinística |
| POST | `/api/monitor` | analisar `{"segments":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:10700`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É um monitor local dos indicadores que você fornece, com dados fictícios na demo. **Não** substitui o órgão rodoviário, a Polícia Rodoviária Federal (PRF), concessionárias nem dados oficiais de tráfego, e não busca tráfego ao vivo. Em emergência, use os canais oficiais.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
