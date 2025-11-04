# Desafio integração do redis ao FastAPI

## Descrição do Desafio
Recentemente, a equipe da Opa Games enfrentou um bug crítico em produção que exigiu um processo manual, repetitivo e desgastante para desativar um jogo. Esse processo envolvia:

* Acessar as VMs e desativá-las.
* Acessar o banco de dados e excluir o registro do jogo para retirá-lo dos fluxos internos.

Para resolver essa ineficiência, o time de inovação propôs a criação de um Gerenciador de Jogos, uma ferramenta para otimizar e automatizar essas operações de cadastro, visualização, atualização e deleção de jogos.

Você foi o escolhido para liderar a implementação desta solução crucial.

## O Objetivo
Desenvolver um sistema robusto de Gerenciamento de Jogos (CRUD) para centralizar e agilizar a administração do ciclo de vida dos jogos da Opa Games.

## Requisitos Funcionais (CRUD de Jogos)
O sistema deve permitir as seguintes operações sobre a entidade Jogo:
* Criação de jogo
    * ID, Nome , Data de lançamento, Data da última atualização
* Busca de jogo por nome e todos os jogos
* Atualização do jogo. Podendo alterar tudo, exceto o ID
* Remoção do jogo

## Requisitos técnicos
1. Será necessária a implementação de um repositório que instanciará o Redis para gerenciamento dos dados, seja criação, leitura, atualização ou remoção.
2. Os endpoint terão que instanciar o repositório do gerenciador de dados para executar as operações do CRUD.
3. Usar FastAPI como framework do sistema.
4. Usar o Docker como orquestrador da aplicação.

## Como Rodar
Com o serviço do docker rodando na máquina, entre no diretório do projeto e rode o docker compose.
```bash
docker compose up
```
