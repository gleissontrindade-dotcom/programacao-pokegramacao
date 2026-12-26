# ⚡ Pokégramação: gestão de um estádio Pokémon em Python

**Programação** · Licenciatura em Ciência de Dados (pós-laboral) · Iscte · 2026/27
Trabalho individual · **Nota: 20/20** (testes automáticos 20 · teste prático 20; nota provisória)

![Python](https://img.shields.io/badge/python-3670A0?style=flat&logo=python&logoColor=ffdd54)
![POO](https://img.shields.io/badge/programação%20orientada%20a%20objetos-555?style=flat)

## O que faz

Um programa de consola para gerir um estádio Pokémon: registar treinadores, gerir as equipas, fazer batalhas e ver estatísticas. Os dados de Pokémon e de treinadores são lidos de ficheiros de texto e podem ser gravados de novo.

## Como está organizado

| Classe | Responsabilidade |
|---|---|
| `Pokemon` | Nome, tipos e nível (1 a 100), com subida de nível |
| `Pokedex` | Lê as espécies de `pokemon.txt` e gera Pokémon, incluindo aleatórios |
| `Treinador` | Equipa de até 6 Pokémon, vitórias e experiência total da equipa |
| `EstadioPokemon` | Treinadores, batalhas, ficheiros e estatísticas |

**Menus:** menu principal → menu de treinador (ver equipa, capturar, remover, batalhar) · gestão do estádio (listar, adicionar, carregar e gravar treinadores) · estatísticas.

**Estatísticas:** top 10 de treinadores, média de vitórias, equipa mais experiente, Pokémon mais comum e distribuição dos tipos em percentagem.

## Conceitos usados

- Classes, atributos privados e propriedades (`@property`)
- `__str__` e `__eq__`
- Exceções (`ValueError`) para validar dados, separadas da interação com o utilizador
- Leitura e escrita de ficheiros de texto
- Listas, dicionários e contagens

As classes não usam `print()` nem `input()`; toda a interação fica nos menus.

## Como correr

```bash
python projeto.py
```

`pokemon.txt` e `treinadores.txt` têm de estar na mesma pasta. Para carregar os treinadores de exemplo: menu **2. Gerir estádio Pokémon** → **3. Carregar treinadores** → `treinadores.txt`.

## Autor

Gleisson Trindade
