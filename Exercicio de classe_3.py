
from datetime import datetime

class Evento:
    total_eventos = 0  # Atributo de classe

    def __init__(self, titulo: str, data_hora: datetime, descricao: str):
        self.titulo = titulo
        self.data_hora = data_hora
        self.descricao = descricao
        self.is_concluido = False
        Evento.total_eventos += 1

    def isConcluido(self):
        """Atualiza is_concluido se a data já passou."""
        if self.data_hora < datetime.now():
            self.is_concluido = True
        return self.is_concluido

    @classmethod
    def num_eventos(cls):
        """Retorna o número total de eventos criados."""
        return cls.total_eventos

    @staticmethod
    def valida_evento(nome, data_hora, descricao):
        """Valida os tipos de nome, data_hora e descricao."""
        return (
            isinstance(nome, str) and
            isinstance(data_hora, datetime) and
            isinstance(descricao, str)
        )

    def __str__(self):
        return (f"Evento: {self.titulo}, "
                f"Data: {self.data_hora}, "
                f"Descrição: {self.descricao}, "
                f"Concluído: {self.is_concluido}")

    # Métodos de comparação (baseados em data_hora)
    def __eq__(self, other):
        return self.data_hora == other.data_hora

    def __ne__(self, other):
        return self.data_hora != other.data_hora

    def __lt__(self, other):
        return self.data_hora < other.data_hora

    def __le__(self, other):
        return self.data_hora <= other.data_hora

    def __gt__(self, other):
        return self.data_hora > other.data_hora

    def __ge__(self, other):
        return self.data_hora >= other.data_hora
