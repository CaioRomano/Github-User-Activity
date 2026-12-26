# GitHub User Activity

[English](README.md) | **Português**

Ferramenta de linha de comando que mostra no terminal a atividade pública recente de um usuário do GitHub.

É escrita em Python, não tem dependências de terceiros e não exige conta nem token do GitHub.

## Uso

```
github-user-activity github-activity <usuario-do-github>
```

| Argumento | Descrição |
|---|---|
| `github-activity` | Palavra fixa que inicia o script |
| `<usuario-do-github>` | Usuário do GitHub cuja atividade será mostrada |

Exemplo:

```
$ uv run github-user-activity github-activity CaioRomano
Output:
- Deleted branch feat/create-api in CaioRomano/Github-User-Activity
- Created branch feat/formatters in CaioRomano/Github-User-Activity
- Pushed 5 commits to CaioRomano/Github-User-Activity
```

As mensagens do programa são exibidas em inglês. Se o usuário não tiver atividade pública recente, apenas `Output:` é impresso. Use `--help` para ver os argumentos disponíveis.

## Como funciona

1. **CLI** (`cli/`): lê os argumentos e valida o nome de usuário.
2. **API** (`api/`): busca os eventos recentes do usuário na API do GitHub. Para cada push, uma segunda requisição obtém o número de commits.
3. **Formatters** (`formatters/`): transformam cada evento em uma mensagem legível, de acordo com o seu tipo.

O `main.py` conecta essas partes. Erros da API, como um usuário que não existe, são mostrados como mensagem no terminal.

> **Observação:** sem autenticação, o GitHub permite 60 requisições por hora. Cada execução usa uma requisição, mais uma para cada push listado.

> **Limitação:** só há suporte a pushes em repositórios do próprio usuário. Se a atividade recente incluir um push em um repositório de uma organização ou de outro usuário, a listagem para nesse evento com a mensagem "username not found".

## Requisitos

- **Windows ou Ubuntu**, os sistemas em que o projeto é testado.
- **[Python](https://www.python.org/) 3.13 ou superior.** O uv o baixa automaticamente se ele não estiver instalado.
- **[uv](https://docs.astral.sh/uv/)**, para instalar e executar o projeto.
- **[Git](https://git-scm.com/)**, para clonar o repositório.
- **Acesso à internet**, para consultar a API do GitHub.

Não há pacotes Python de terceiros para instalar: o projeto usa apenas a biblioteca padrão.

## Instalação

### Windows (PowerShell)

1. Instale o uv e reabra o terminal:

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. Clone o repositório:

   ```powershell
   git clone https://github.com/CaioRomano/Github-User-Activity.git
   cd Github-User-Activity
   ```

3. Instale o projeto:

   ```powershell
   uv sync
   ```

### Ubuntu

1. Instale o Git, o curl e o uv e reabra o terminal:

   ```bash
   sudo apt update
   sudo apt install -y git curl
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Clone o repositório:

   ```bash
   git clone https://github.com/CaioRomano/Github-User-Activity.git
   cd Github-User-Activity
   ```

3. Instale o projeto:

   ```bash
   uv sync
   ```

## Executando o projeto

Rode os comandos abaixo a partir da pasta do projeto. Eles funcionam no Windows e no Ubuntu e produzem o mesmo resultado. Troque `octocat` pelo usuário que quiser.

**Comando do projeto** (recomendado), definido no `pyproject.toml`:

```
uv run github-user-activity github-activity octocat
```

**Pacote**, por meio do `__main__.py`:

```
uv run python -m github_user_activity github-activity octocat
```

**Arquivo principal**, por meio do `main.py`:

```
uv run python src/github_user_activity/main.py github-activity octocat
```

### Sem `uv run`

Ative o ambiente virtual criado pelo `uv sync`:

```powershell
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

```bash
# Ubuntu
source .venv/bin/activate
```

Depois, rode qualquer um dos comandos acima sem `uv run`:

```
github-user-activity github-activity octocat
```

### Sem clonar o repositório

Com o uv e o Git instalados, execute diretamente do GitHub:

```
uvx --from git+https://github.com/CaioRomano/Github-User-Activity github-user-activity github-activity octocat
```

## Executando os testes

```
uv run python -m unittest -v
```
