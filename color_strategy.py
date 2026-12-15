RESET = "\033[0m"


class ColorStrategy:
    def colorir(self, texto):
        pass


class DebugColor(ColorStrategy):
    def colorir(self, texto):
        return "\033[36m" + texto + RESET  # ciano


class InfoColor(ColorStrategy):
    def colorir(self, texto):
        return "\033[32m" + texto + RESET  # verde


class WarnColor(ColorStrategy):
    def colorir(self, texto):
        return "\033[33m" + texto + RESET  # amarelo


class ErrorColor(ColorStrategy):
    def colorir(self, texto):
        return "\033[31m" + texto + RESET  # vermelho
