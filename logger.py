from log_level import LogLevel
from color_strategy import DebugColor, InfoColor, WarnColor, ErrorColor


class Logger:
    def __init__(self, level, tag, prefix, sufix, uppercase):
        self.level = level
        self.tag = tag
        self.prefix = prefix
        self.sufix = sufix
        self.uppercase = uppercase
        self.strategy = self.escolher_strategy()

    def escolher_strategy(self):
        if self.level == LogLevel.DEBUG:
            return DebugColor()
        elif self.level == LogLevel.INFO:
            return InfoColor()
        elif self.level == LogLevel.WARN:
            return WarnColor()
        else:
            return ErrorColor()

    def log(self, mensagem):
        texto = self.prefix + self.level.name + self.sufix + " " + self.tag + mensagem
        if self.uppercase:
            texto = texto.upper()
        print(self.strategy.colorir(texto))
