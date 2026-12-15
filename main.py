from log_level import LogLevel
from logger_builder import LoggerBuilder
from logger_factory import LoggerFactory

debug = LoggerBuilder().level(LogLevel.DEBUG).build()
info = LoggerBuilder().level(LogLevel.INFO).tag("API: ").build()
warn = LoggerBuilder().level(LogLevel.WARN).prefix("<").sufix(">").build()
error = LoggerBuilder().level(LogLevel.ERROR).uppercase(False).build()

debug.log("Iniciando o sistema")
info.log("Servidor rodando na porta 8080")
warn.log("Memoria quase cheia")
error.log("Erro ao conectar no banco")

info2 = LoggerBuilder().level(LogLevel.INFO).tag("API: ").build()
print()
print("info e info2 sao o mesmo objeto?", info is info2)
print("Quantidade de loggers criados:", len(LoggerFactory.loggers))
