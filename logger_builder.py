from log_level import LogLevel
from logger_factory import LoggerFactory

class LoggerBuilder:
    def __init__(self):
        self._level = LogLevel.DEBUG
        self._tag = "APP: "
        self._prefix = "["
        self._sufix = "]"
        self._uppercase = True

    def level(self, level):
        self._level = level
        return self

    def tag(self, tag):
        self._tag = tag
        return self

    def prefix(self, prefix):
        self._prefix = prefix
        return self

    def sufix(self, sufix):
        self._sufix = sufix
        return self

    def uppercase(self, uppercase):
        self._uppercase = uppercase
        return self

    def build(self):
        return LoggerFactory.get_logger(
            self._level, self._tag, self._prefix, self._sufix, self._uppercase
        )
