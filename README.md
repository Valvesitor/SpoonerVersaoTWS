# Spooner • ForgePed Studio

Esta e uma versao modificada do Spooner para RedM, distribuida como free resource pela ForgePed Studio.

Base original: [kibook/spooner](https://github.com/kibook/spooner). Esta edição usa o port RedM [Spooni-Development/spooni_spooner](https://github.com/Spooni-Development/spooni_spooner) e mantém as melhorias da ForgePed para localizar Peds do servidor.

## ⚠️ Importante

Ao baixar pelo GitHub, a pasta pode vir com outro nome, por exemplo:

```txt
pasta-do-download-main
```

Antes de colocar no servidor, renomeie a pasta para:

```txt
forgeped_spooner
```

O nome oficial desta edição é forgeped_spooner. Ao substituir a pasta antiga, não inicie as duas versões juntas.

Exemplo correto:

```txt
resources/[scripts]/forgeped_spooner
```

No `server.cfg`, use:

```cfg
ensure forgeped_spooner
```

## Informacoes

| Campo          | Valor                  |
| -------------- | ---------------------- |
| Nome           | Spooner • ForgePed Studio     |
| Categoria      | Free Resource          |
| Base original  | kibook/spooner         |
| Modificado por | ForgePed Studio |
| Plataforma     | RedM                   |
| Status         | Gratuito               |

## Atualização v5 — ForgePed

Base RedM integrada: Spooni v5, commit [d8f3c30](https://github.com/Spooni-Development/spooni_spooner/commit/d8f3c30d4ab052f1066f19a95d0eb301eb075a9c), de 12 de agosto de 2026. Aplicamos os commits posteriores à v4, mantendo o scanner de Peds, as listas de assets e os arquivos de permissão da edição ForgePed.

* Gizmo 3D integrado para mover e rotacionar entidades, com câmera orbital. Não exige outra dependência de gizmo.
* Base de entidades em ordem de criação, ordenação por nome, seleção múltipla com Ctrl/Alt e seleção de intervalo com Shift.
* Mover, exportar e excluir a seleção em lote, usando as permissões existentes.
* Lista de objetos sem limite artificial de 300 itens, com busca e favoritos.
* Correções de janela NUI, restauração da câmera do Spooner, estado congelado dos objetos e frequência da atualização de handles.
* Interface ForgePed preta e dourada, logo oficial, títulos dos painéis e controles localizados.

Os arquivos originais de dados e as configurações `Config.ServerPeds`, `Config.PedResourcePathHints` e `Config.PedScanDirectories` foram preservados. Faça backup da instalação e das bases salvas antes de atualizar.

## O que foi alterado

* Script ajustado para uso em servidores RedM.
* Interface ajustada para o identidade visual ForgePed.
* Nova funcao para localizar peds/metapeds carregados no servidor.
* Suporte a peds em formatos comuns de resource, como `stream`, `data_files`, `data` e `metapeds`.
* Suporte a pastas customizadas via `Config.PedResourcePathHints`.
* Suporte a lista manual de peds via `Config.ServerPeds`.
* Ajustes internos para facilitar uso, busca e organizacao.
* Resource preparado para distribuicao como free resource.

## Peds do servidor

Esta versao tenta encontrar automaticamente os peds/metapeds que estao iniciados no servidor. O scanner procura modelos em resources ativos, arquivos `.ymt`, manifests e `data_files/metapeds.ymt`.

Se algum pack estiver em uma pasta com nome diferente, adicione o nome em `shared/config.lua`:

```lua
Config.PedResourcePathHints = {
    '[peds]',
    'custompeds',
    'personagens',
    'characters',
    'minha_pasta_de_peds',
}
```

Se algum modelo ainda nao aparecer, force manualmente:

```lua
Config.ServerPeds = {
    'cs_nome_do_ped',
}
```

Depois de adicionar ou iniciar novos peds, use no console:

```text
spooner_rescan_peds
```

## Instalacao

1. Baixe o resource.
2. Renomeie a pasta baixada para `forgeped_spooner`.
3. Coloque a pasta `forgeped_spooner` dentro da sua pasta `resources`.
4. Garanta que a dependencia `uiprompt` esteja instalada.
5. Adicione no seu `server.cfg`:

```cfg
ensure forgeped_spooner
```

6. Adicione tambem as permissoes:

```cfg
exec @forgeped_spooner/permissions.cfg
```

Ou configure manualmente:

```cfg
add_ace group.admin spooner.view allow
add_ace group.admin spooner.spawn allow
add_ace group.admin spooner.modify.own allow
add_ace group.admin spooner.delete.own allow
add_ace group.admin spooner.properties allow

add_ace group.admin spooner.noEntityLimit allow
add_ace group.admin spooner.modify.other allow
add_ace group.admin spooner.delete.other allow
```

7. Reinicie o servidor.

## Comandos

| Comando                 | Funcao                                  |
| ----------------------- | --------------------------------------- |
| `/spooner`              | Abre ou fecha o spooner                 |
| `/spooner_db`           | Abre o menu de database                 |
| `/spooner_savedb`       | Abre o menu de salvar/carregar database |
| `spooner_refresh_perms` | Recarrega permissoes dos players        |
| `spooner_rescan_peds`   | Reescaneia peds/metapeds do servidor    |

## Controles principais

| Controle        | Funcao                               |
| --------------- | ------------------------------------ |
| W/A/S/D         | Mover                                |
| Space/Shift     | Subir/descer                         |
| E               | Spawnar                              |
| Clique esquerdo | Selecionar/anexar/desanexar entidade |
| Clique direito  | Deletar entidade selecionada         |
| C/V             | Rotacionar                           |
| B               | Trocar eixo de rotacao               |
| Q/Z/Setas       | Ajustar posicao                      |
| F               | Abrir menu de spawn                  |
| X               | Abrir database                       |
| Tab             | Abrir propriedades                   |
| J               | Abrir salvar/carregar database       |
| Delete          | Sair do spooner                      |

## Menus

### Spawn

O menu de spawn possui listas pesquisaveis para peds, veiculos, objetos, propsets, pickups e outros tipos suportados.

Se um modelo nao estiver na lista, ainda e possivel digitar o nome completo no campo de busca e usar `Criar por Nome`, desde que o player tenha permissao para spawn por nome.

### Database

O menu de database armazena as entidades criadas. Entidades spawnadas entram automaticamente no database atual.

* Clique esquerdo abre a entidade no menu de propriedades.
* Clique direito deleta a entidade.
* Ctrl/Alt + clique alterna a seleção; Shift + clique seleciona um intervalo. Use os botões de Mover, Exportar ou Excluir para ações em lote.
* **Excluir tudo** remove todas as entidades da base conforme as permissões existentes.
* O botão de ordenação alterna entre ordem de criação e nome.

### Propriedades

O menu de propriedades permite editar posicao, rotacao, congelamento, visibilidade, colisao, vida, invencibilidade, anexos e opcoes especificas de ped/veiculo. O botão **Gizmo 3D** abre a edição visual de posição e rotação.

### Salvar e carregar

O menu de salvar/carregar permite guardar databases por nome e carregar depois.

* Para salvar, digite um nome e clique em `Save`.
* Para carregar, clique no nome salvo.
* Para deletar, clique com o botao direito no nome salvo.
* Para importar/exportar, use `Import/Export`.

## Importacao e exportacao

Formatos suportados:

| Formato         | Exporta | Importa |
| --------------- | ------- | ------- |
| YMAP            | Sim     | Sim     |
| Map Editor XML  | Sim     | Sim     |
| Spooner DB JSON | Sim     | Sim     |
| Spooner Backup  | Sim     | Sim     |
| Prop Loader     | Sim     | Sim     |
| propplacer JSON | Sim     | Nao     |

## Creditos

Este resource e baseado no projeto original:

* [kibook/spooner](https://github.com/kibook/spooner) — projeto original.
* [Spooni-Development/spooni_spooner](https://github.com/Spooni-Development/spooni_spooner) — port RedM e atualizações v5; contribuições de StarBoyDusk e demais colaboradores.
* [GlitchOo/gs_gizmo](https://github.com/GlitchOo/gs_gizmo) — gizmo integrado pela Spooni.
* ForgePed Studio (Valvesitor) — personalização visual, scanner de Peds e integração desta edição.

Todos os créditos e avisos de autoria dos componentes originais permanecem com seus respectivos autores.

A ForgePed Studio realizou apenas modificacoes, ajustes, organizacao e adicao de funcoes nesta versao.

## Suporte

Este e um resource gratuito da ForgePed Studio.

Para suporte técnico desta edição, abra um ticket no [Discord oficial da ForgePed Studio](https://discord.gg/E5y3RYgJvN).


## Migração do nome do resource

O ZIP ForgePed contém a pasta forgeped_spooner. Pare a versão antiga antes de iniciar a nova e altere o ensure e exec no server.cfg. Os comandos e permissões existentes spooner.* foram mantidos.

Antes da troca, exporte os projetos importantes pelo menu J > Importar/Exportar > Spooner Backup. Na primeira inicialização da NUI, a edição ForgePed tenta copiar os projetos DB_ e os favoritos locais dos resources antigos spooni_spooner e spooner para o namespace novo, sem excluir ou sobrescrever dados. A migração automática depende da disponibilidade dos métodos KVP externos no cliente RedM; se necessário, use o backup exportado para importar os projetos na nova edição. Não remova backups ou o resource antigo até confirmar os seus projetos.

Para repetir a tentativa manualmente, use forgeped_spooner_migrate no console do cliente. Isso copia somente registros ausentes; pode importar novamente projetos que foram excluídos no namespace novo.