python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

pip install rich
projeto_rich/
│
├── main.py
├── personalizador/
│   ├── __init__.py
│   ├── layout.py
│   ├── painel.py
│   ├── progresso.py
│   ├── estilo.py
"""Módulo layout: funcionalidades de layout do Rich."""

from rich.console import Console
from rich.columns import Columns

console = Console()

def layout_colunas_simples(texto: str, isArquivo: bool = False):
    """Exibe o texto em colunas simples."""
    content = _load_text(texto, isArquivo)
    columns = Columns([content]*3)
    console.print(columns)

def layout_colunas_com_estilo(texto: str, isArquivo: bool = False):
    """Exibe o texto com colunas e estilo personalizado."""
    content = _load_text(texto, isArquivo)
    columns = Columns([f"[bold magenta]{content}[/]"]*2, expand=True)
    console.print(columns)

def _load_text(texto, isArquivo):
    return open(texto).read() if isArquivo else texto
"""Módulo painel: funcionalidades de painéis do Rich."""

from rich.console import Console
from rich.panel import Panel

console = Console()

def painel_simples(texto: str, isArquivo: bool = False):
    """Exibe o texto dentro de um painel simples."""
    content = _load_text(texto, isArquivo)
    console.print(Panel(content))

def painel_colorido(texto: str, isArquivo: bool = False):
    """Exibe o texto dentro de um painel com borda colorida."""
    content = _load_text(texto, isArquivo)
    console.print(Panel(content, border_style="cyan", title="Informação"))

def _load_text(texto, isArquivo):
    return open(texto).read() if isArquivo else texto
"""Módulo progresso: funcionalidades de barra de progresso do Rich."""

from rich.progress import track
import time

def progresso_simples(texto: str, isArquivo: bool = False):
    """Simula progresso enquanto imprime caracteres do texto."""
    content = _load_text(texto, isArquivo)
    for char in track(content, description="Imprimindo..."):
        time.sleep(0.01)
        print(char, end='', flush=True)
    print()

def progresso_lento(texto: str, isArquivo: bool = False):
    """Simula progresso mais lento."""
    content = _load_text(texto, isArquivo)
    for char in track(content, description="Processando..."):
        time.sleep(0.05)
        print(char, end='', flush=True)
    print()

def _load_text(texto, isArquivo):
    return open(texto).read() if isArquivo else texto
"""Módulo estilo: aplica estilos com Rich."""

from rich.console import Console

console = Console()

def estilo_negrito(texto: str, isArquivo: bool = False):
    """Aplica estilo negrito ao texto."""
    content = _load_text(texto, isArquivo)
    console.print(f"[bold]{content}[/bold]")

def estilo_arcoiris(texto: str, isArquivo: bool = False):
    """Aplica múltiplas cores ao texto (arco-íris)."""
    content = _load_text(texto, isArquivo)
    colors = ["red", "yellow", "green", "cyan", "blue", "magenta"]
    styled = "".join(f"[{colors[i % len(colors)]}]{c}[/]" for i, c in enumerate(content))
    console.print(styled)

def _load_text(texto, isArquivo):
    return open(texto).read() if isArquivo else texto
import argparse
import personalizador.layout as layout
import personalizador.painel as painel
import personalizador.progresso as progresso
import personalizador.estilo as estilo

modulos = {
    "layout": layout,
    "painel": painel,
    "progresso": progresso,
    "estilo": estilo
}

funcoes_disponiveis = {
    "layout": ["layout_colunas_simples", "layout_colunas_com_estilo"],
    "painel": ["painel_simples", "painel_colorido"],
    "progresso": ["progresso_simples", "progresso_lento"],
    "estilo": ["estilo_negrito", "estilo_arcoiris"]
}

parser = argparse.ArgumentParser(description="Impressão formatada com Rich.")
parser.add_argument("texto", help="Texto ou caminho do arquivo a ser impresso.")
parser.add_argument("-a", "--arquivo", action="store_true", help="Indica se o texto é um arquivo.")
parser.add_argument("-m", "--modulo", required=True, choices=modulos.keys(), help="Módulo: layout, painel, progresso, estilo")
parser.add_argument("-f", "--funcao", required=True, help="Função do módulo. Use -m para ver opções.")

args = parser.parse_args()

modulo = modulos.get(args.modulo)

if args.funcao not in funcoes_disponiveis[args.modulo]:
    print(f"Função inválida. Funções disponíveis para {args.modulo}: {funcoes_disponiveis[args.modulo]}")
else:
    funcao = getattr(modulo, args.funcao)
    funcao(args.texto, args.arquivo)
pydoc -w personalizador.layout
pydoc -w personalizador.painel
pydoc -w personalizador.progresso
pydoc -w personalizador.estilo
# Exemplo com string direta
python main.py "Olá mundo!" -m painel -f painel_colorido

# Exemplo com arquivo
python main.py exemplo.txt -a -m estilo -f estilo_arcoiris
