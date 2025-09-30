from datetime import datetime

class Evento:
    # Atributo de classe
    total_eventos = 0

    def __init__(self, titulo: str, data_hora: datetime, descricao: str):
        self.titulo = titulo
        self.data_hora = data_hora
        self.descricao = descricao
        self.is_concluido = False

        Evento.total_eventos += 1  # Incrementa contador de eventos

# Testando a classe com duas instâncias
evento1 = Evento("Reunião de equipe", datetime(2025, 10, 2, 14, 30), "Reunião mensal com a equipe de desenvolvimento.")
evento2 = Evento("Apresentação", datetime(2025, 10, 5, 9, 0), "Apresentação do projeto para os stakeholders.")

# Imprimindo os atributos das instâncias
for i, evento in enumerate([evento1, evento2], start=1):
    print(f"Evento {i}:")
    print(f"  Título: {evento.titulo}")
    print(f"  Data e Hora: {evento.data_hora}")
    print(f"  Descrição: {evento.descricao}")
    print(f"  Concluído: {evento.is_concluido}")
    print()

# Imprimindo o total de eventos criados (atributo de classe)
print(f"Total de eventos criados: {Evento.total_eventos}")
