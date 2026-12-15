from logger import Logger

class LoggerFactory:
    loggers = {}

    @staticmethod
    def get_logger(level, tag, prefix, sufix, uppercase):
        chave = (level, tag, prefix, sufix, uppercase)

        if chave not in LoggerFactory.loggers:
            LoggerFactory.loggers[chave] = Logger(level, tag, prefix, sufix, uppercase)

        return LoggerFactory.loggers[chave]
