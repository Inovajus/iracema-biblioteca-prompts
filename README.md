# Biblioteca de Prompts · Iracema — site HTML

Site estático (arquivo único, sem servidor) para consultar a biblioteca de prompts curada para o **Iracema** (ambiente de LLM da Justiça Federal no Ceará). Identidade visual **INOVAJUS — Eixo III** (canvas escuro, ADR-0002).

## Como abrir

Abra `index.html` no navegador. Pelo Windows:

```
\\wsl.localhost\Ubuntu\home\victor\iracema-biblioteca-prompts\index.html
```

Funciona offline, por duplo clique. Não precisa de internet (exceto para carregar as fontes do Google Fonts; sem internet, cai nas fontes do sistema).

## O que tem

Três abas:

1. **Guia de Uso** — guia acessível para o servidor: o que é o Iracema, os 3 passos, como preencher os campos, como conferir a resposta, regras de ouro de segurança, quando não usar, glossário.
2. **Biblioteca (119)** — todos os prompts curados, com busca, filtro por núcleo e cards com botões **copiar Instruções** / **copiar Prompt** + nível de conferência.
3. **Prompts-Base (12)** — prompts parametrizáveis por `{LENTE}` que consolidam 43 fichas.

Botão **✏️ Editar** (topo) torna os textos do Guia editáveis na própria página.

## Estrutura

```
index.html          O site inteiro (HTML + CSS + JS).
data/prompts.js     Os dados (119 + 12 prompts) — window.IRACEMA_DATA.
assets/             Logo INOVAJUS.
gerar-dados.py      Regenera data/prompts.js a partir da curadoria.
```

## Regenerar os dados

Os dados são gerados a partir da pasta de curadoria em
`/mnt/c/Victor/Privativo/Usina do Tempo/Projeto Curso de IA JFCE/Curadoria de Prompts/`
(arquivos `NN-*.md` + `_split-iracema/*.split.md` + `Prompts-Base Comuns/`).

Para atualizar após editar a curadoria:

```
python3 gerar-dados.py
```

## Identidade visual

Tokens e padrão replicados de
`/home/victor/projetos/02-inovajus/inovajus-eixo3/decks-web/_shared/` (handouts ADR-0006):
canvas `#121212` com glows azul/verde, Cormorant Garamond + Plus Jakarta Sans + JetBrains Mono,
destaque azul `#00A0E3`. Qualquer mudança de identidade deve seguir aquele `_shared`.
