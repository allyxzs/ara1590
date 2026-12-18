<p align="center"><img src="assets/demo.gif" alt="ARA 1590 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1590 logo" width="120"></p>

# ARA 1590 — Legal Aid Finder Notebook

**Prepárese para buscar asistencia legal gratuita o un defensor público: documentos reunidos, costos para obtenerlos y qué llevar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1590/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1590 es un agente local y privado (courthouse door guide). Usted proporciona una lista JSON de elementos — cada uno con importe (USD), peso/prioridad, estado (in hand / missing), marca de atención (may need certified copy), desplazamiento en días y grupo — y calcula una puntuación ponderada, totales, marcados, vencidos y observaciones concretas, como lagunas de alta prioridad. Todo se ejecuta en su máquina; la demo usa datos ficticios fijos (fecha de referencia 2026-12-18).

- Trilingual interface EN (default) / PT / ES with selector and saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself
- Python, standard library only, zero dependencies

## Interfaz

![ARA 1590](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

```bash
./bin/ara1590 demo
./bin/ara1590 assess exemplo/documentos.json
./bin/ara1590 grafico assets/grafico.svg
./bin/ara1590 serve   # http://127.0.0.1:15900
make check
```

## Demo determinista

```text
ARA 1590 — Legal Aid Finder Notebook (demo, 2026-12-18)
score 59/100 · items 8 · total 90.00 USD · done 4/8 · flagged 3 · overdue 0
- ID document 0.00 USD in hand
- Proof of income 0.00 USD in hand
- Proof of address 15.00 USD missing
- Case documents 40.00 USD in hand · may need certified copy
- Household composition declaration 0.00 USD missing
- Bank statements (3 months) 0.00 USD missing · may need certified copy
- Court notice copy 10.00 USD in hand
- Prior decisions in the case 25.00 USD missing · may need certified copy
insight: High-priority gap: Proof of address (missing).
insight: High-priority gap: Bank statements (3 months) (missing).
insight: May need certified copy items: 3 of 8, 72% of the total USD.
insight: Partly ready; close the high-priority gaps first.
```

## Entrada de ejemplo

`exemplo/documentos.json` — fictional, fixed data, fully offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1590","porta":15900}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/assess` | analyze a JSON body in the example format |

## Pruebas

Las pruebas cubren la puntuación central, el gráfico determinista, la demo y la interfaz trilingüe (diccionarios EN/PT/ES con las mismas claves, selector de idioma y los tres README enlazados).

```bash
make check
```

## Privacidad

Escucha solo en 127.0.0.1, sin red externa, sin CDN, sin telemetría, solo biblioteca estándar, cero dependencias. Sus datos nunca salen de la máquina.

## Límites honestos

Límites honestos: esta herramienta solo organiza la información que usted proporciona. No es asesoramiento legal y no sustituye a un abogado, defensor público, tribunal, mediador, árbitro, organismo de protección al consumidor, regulador funerario o de cementerios, ni a ningún otro profesional cualificado u organismo oficial. Las reglas, tarifas, derechos y plazos varían según el lugar y cambian con el tiempo: confirme todo con la autoridad competente o un profesional cualificado antes de actuar.

## Licencia

MIT © 2026 allyxzs
