# Amém?

Jogo de cartas de blefe para 2 a 6 pessoas, cada um no seu celular. Você diz que tem uma carta, faz a ação dela, e qualquer um na mesa pode duvidar tocando em **Amém?**.

**Jogar agora:** https://danielmgallina-prog.github.io/amem/

## O que já funciona

- Entrar só com o nome, sem conta e sem instalar nada.
- Três jeitos de jogar: vários celulares (mesa com código de 4 letras), um celular passando de mão em mão e treino contra robôs em três níveis.
- Seis eras, todas liberadas: Gênesis, Êxodo, Reis, Exílio, Atos e Hoje. Cada era tem cinco personagens e um par de cartas próprio.
- Na era Hoje, quem cria a mesa escolhe as cartas: Clássico, os pacotes Reforma, Missões e Avivamento, sorteio ou carta por carta.
- Cada era bíblica tem regra, moeda e jeito de vencer próprios. Hoje é o jogo base.
- Quatro idiomas (português, inglês, espanhol e francês; os textos das regras de cada era ainda estão só em português) e instalação como aplicativo no celular.

## O que ainda não entrou

- Conta e login, dracmas, loja, ligas, ranqueado, ofensiva e coleção.
- A regra dos lados do pacote Reforma (Renovado e Tradicional, mudar de lado e reserva). Hoje o pacote só troca a Missionária pelo Presbítero.
- As telas novas do aplicativo (barra de baixo, perfil, loja). A interface atual é a do jogo de mesa.

## Como é feito

Uma página só, sem servidor próprio: os celulares de uma mesa se ligam direto uns aos outros (PeerJS), e quem cria a mesa guarda o estado da partida.

- `index.html`: o jogo pronto, gerado a partir de `fonte/`.
- `fonte/index.src.html`: o código-fonte em português. `fonte/montar.py` aplica as traduções de `fonte/i18n_data.py` e gera o `index.html` e o `versao.json`. Precisa de Python 3 e de Node com o pacote `acorn`.
- `img/`: os personagens de cada era.
- `sw.js` e `manifest.webmanifest`: instalação no celular e uso sem internet no modo de um celular.
- `servidor.js`: opcional, para jogar em vários celulares no mesmo Wi-Fi sem internet (`node servidor.js`).
