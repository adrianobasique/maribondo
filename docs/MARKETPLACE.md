# Marketplace Universo Basique

O [catálogo](../.agents/plugins/marketplace.json) usa o identificador estável `universo-basique`. A origem local de cada plugin é relativa à raiz do repositório obtido pelo Codex. A instalação pelo GitHub depende da publicação do catálogo e de todo o diretório do plugin na mesma revisão.

Consulte as [instruções de instalação e remoção](../README.md#instalar-pelo-github) e a [documentação de plugins do Codex](https://developers.openai.com/plugins/build/plugins).

## Como o Maribondo é empacotado

Edite as instruções no [agente original](../.codex/agents/maribondo.toml) e nas [skills originais](../.agents/skills/). A apresentação e a versão do plugin ficam no [manifesto](../plugins/maribondo/plugin.json). O [gerador](../scripts/build-plugin.py) produz os demais arquivos da pasta do plugin.

- A skill `maribondo:maribondo` recebe as instruções do TOML e usa caminhos relativos ao pacote.
- As oito especialidades apontam para a coordenação antes da execução. As referências entre skills recebem o prefixo do plugin.
- Os ícones, o avatar com notebook, os templates, a licença e o aviso de identidade visual acompanham a distribuição.

Ao publicar mudanças, atualize a versão do manifesto e gere o pacote novamente. Revise o conteúdo gerado e inclua-o junto das fontes. O usuário final não precisa executar o gerador.

## Validação local

Na raiz do repositório, com Python 3.11 ou superior, Git e Codex CLI disponíveis:

```bash
python3 scripts/build-plugin.py
python3 scripts/build-plugin.py --check
python3 scripts/test-plugin.py
```

O primeiro comando gera os arquivos. O segundo apenas confere a sincronia. O teste cria um repositório Git temporário com o catálogo e os plugins, clona esse repositório localmente e configura um perfil isolado. A partir de uma pasta vazia, registra o catálogo, instala o plugin, compara os arquivos com o pacote, verifica os vínculos de coordenação e remove o plugin e o catálogo. O teste não publica nada nem usa uma sessão de modelo.

Para uma verificação manual antes da publicação, em um perfil de teste e na raiz desta cópia, substitua o comando de registro remoto por `codex plugin marketplace add .`. Mantenha a pasta disponível enquanto usar essa origem. Use os mesmos comandos de instalação e remoção do README.

## Adicionar outro plugin

1. Escolha um identificador exclusivo e crie `plugins/<identificador>/plugin.json`, com recursos autocontidos e caminhos relativos.
2. Acrescente uma entrada ao array `plugins` do catálogo com o mesmo nome e `source.path` igual a `./plugins/<identificador>`. Revise categoria, autenticação e política de instalação.
3. Mantenha o plugin opcional e preserve as entradas existentes. O gerador do Maribondo só gerencia sua própria pasta.
4. Confira a descoberta com `codex plugin list --marketplace universo-basique --available --json` e teste separadamente a instalação e a remoção da nova entrada em um perfil isolado.
