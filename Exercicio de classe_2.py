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
        """Verifica se o evento está no passado e marca como concluído."""
        if self.data_hora < datetime.now():
            self.is_concluido = True
        return self.is_concluido

    @classmethod
    def num_eventos(cls):
        """Retorna o número total de eventos criados."""
        return cls.total_eventos

    @staticmethod
    def valida_evento(nome, data_hora, descricao):
        """
        Valida os tipos dos argumentos para criação de um evento.
        Retorna True se forem válidos, False caso contrário.
        """
        return (
            isinstance(nome, str)
            and isinstance(data_hora, datetime)
            and isinstance(descricao, str)
        )
