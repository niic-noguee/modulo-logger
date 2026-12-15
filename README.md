# Módulo Logger

Trabalho da disciplina de Arquitetura de Software (IFCE Jaguaruana)

Módulo que imprime mensagens formatadas e coloridas no terminal de acordo com o nível de importância (DEBUG, INFO, WARN e ERROR).

**Autor:** Nicolly S. S. Nogueira

## Padrões de projeto utilizados

| Padrão | Tipo | Arquivo | Função no projeto |
|---|---|---|---|
| Builder | Criacional | `logger_builder.py` | Monta o Logger aos poucos, escolhendo só as opções necessárias |
| Flyweight | Estrutural | `logger_factory.py` | Reaproveita Loggers que têm a mesma configuração |
| Strategy | Comportamental | `color_strategy.py` | Define a cor da mensagem de acordo com o nível |

## Estrutura

```
logger_trabalho/
├── log_level.py        # enum com os níveis
├── color_strategy.py   # estratégias de cor (Strategy)
├── logger.py           # classe Logger
├── logger_factory.py   # fábrica com reaproveitamento (Flyweight)
├── logger_builder.py   # construtor do Logger (Builder)
└── main.py             # exemplo de uso
```

## Como executar

É necessário ter o Python 3 instalado.

```bash
python3 main.py
```

## Exemplo de uso

```python
from log_level import LogLevel
from logger_builder import LoggerBuilder

log = LoggerBuilder().level(LogLevel.INFO).tag("API: ").build()
log.log("Servidor rodando")
```

Saída (em verde):

```
[INFO] API: SERVIDOR RODANDO
```

## Opções do Builder

| Método | Descrição | Padrão |
|---|---|---|
| `level()` | Nível do log (`LogLevel`) | `DEBUG` |
| `tag()` | Texto antes da mensagem | `"APP: "` |
| `prefix()` | Símbolo antes do nível | `"["` |
| `sufix()` | Símbolo depois do nível | `"]"` |
| `uppercase()` | Mensagem em maiúsculas | `True` |

## Cores por nível

| Nível | Cor |
|---|---|
| DEBUG | Ciano |
| INFO | Verde |
| WARN | Amarelo |
| ERROR | Vermelho |
