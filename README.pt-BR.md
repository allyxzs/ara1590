<p align="center"><img src="assets/demo.gif" alt="ARA 1590 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1590 logo" width="120"></p>

# ARA 1590 — Legal Aid Finder Notebook

**Prepare-se para buscar assistência jurídica gratuita ou defensor público: documentos reunidos, custos para obtê-los e o que levar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1590/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1590 é um agente local e privado (courthouse door guide). Você fornece uma lista JSON de itens — cada um com valor (USD), peso/prioridade, estado (in hand / missing), sinal de atenção (may need certified copy), deslocamento em dias e grupo — e ele calcula pontuação ponderada, totais, sinalizados, atrasados e observações concretas, como lacunas de alta prioridade. Tudo roda na sua máquina; a demo usa dados fictícios fixos (data de referência 2026-12-18).

- Trilingual interface EN (default) / PT / ES with selector and saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself
- Python, standard library only, zero dependencies

## Interface

![ARA 1590](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

```bash
./bin/ara1590 demo
./bin/ara1590 assess exemplo/documentos.json
./bin/ara1590 grafico assets/grafico.svg
./bin/ara1590 serve   # http://127.0.0.1:15900
make check
```

## Demo determinística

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

## Entrada de exemplo

`exemplo/documentos.json` — fictional, fixed data, fully offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1590","porta":15900}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/assess` | analyze a JSON body in the example format |

## Testes

Os testes cobrem a pontuação central, o gráfico determinístico, a demo e a interface trilíngue (dicionários EN/PT/ES com as mesmas chaves, seletor de idioma e os três READMEs linkados).

```bash
make check
```

## Privacidade

Escuta somente em 127.0.0.1, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão, zero dependências. Seus dados nunca saem da máquina.

## Limites honestos

Limites honestos: esta ferramenta só organiza as informações que você fornece. Não é aconselhamento jurídico e não substitui advogado, defensor público, tribunal, mediador, árbitro, órgão de defesa do consumidor, regulador funerário ou de cemitérios, nem qualquer outro profissional qualificado ou órgão oficial. Regras, taxas, direitos e prazos variam por lugar e mudam com o tempo — confirme tudo com a autoridade competente ou um profissional qualificado antes de agir.

## Licença

MIT © 2026 allyxzs
