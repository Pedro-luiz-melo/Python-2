def imprimir_intervalo(a, b):
    if a > b:
        print("Valores invalidos")
    else:
        print(a, end=' ')
        imprimir_intervalo(a + 1, b)

# Exemplos:
# imprimir_intervalo(1, 10)
# imprimir_intervalo(-5, -1)
# imprimir_intervalo(5, -5)
# imprimir_intervalo(17, 20)

def imprimir_intervalo(a, b):
    if a > b:
        print("Valores invalidos")
    else:
        print(b, end=' ')
        if a < b:
            imprimir_intervalo(a, b - 1)

def soma_recursiva(n):
    if n <= 1:
        return 1
    else:
        return n + soma_recursiva(n - 1)
print(soma_recursiva(5))  # 15
print(soma_recursiva(13)) # 91

def eh_primo(n, divisor=2):
    if n < 2:
        return False
    if divisor * divisor > n:
        return True
    if n % divisor == 0:
        return False
    return eh_primo(n, divisor + 1)
print(eh_primo(7))  # True
print(eh_primo(10)) # False
def decimal_para_binario(n):
    if n == 0:
        return ""
    else:
        return decimal_para_binario(n // 2) + str(n % 2)

# Lidando com 0:
def binario(n):
    if n == 0:
        return "0"
    return decimal_para_binario(n)
print(binario(13))  # "1101"
print(binario(0))   # "0"
RAIZ_IDX = 0
ESQ_IDX = 1
DIR_IDX = 2
def pre_ordem(arvore):
    if arvore is None:
        return
    print(arvore[RAIZ_IDX], end=' ')
    pre_ordem(arvore[ESQ_IDX])
    pre_ordem(arvore[DIR_IDX])
# Árvore: [raiz, esquerda, direita]
arvore = [4,
          [2, [1, None, None], [3, None, None]],
          [5, None, None]]

pre_ordem(arvore)
# Saída: 4 2 1 3 5
