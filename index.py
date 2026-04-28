import time
import random
from collections import Counter
import heapq


# ALGORITMO 1
def algoritmo_troco(valor, moedas=[100, 50, 25, 10, 5, 1]):
    """
    Retorna o menor número de moedas para formar o valor dado.
    
    Args:
        valor: Valor em centavos a ser trocado
        moedas: Lista de denominações disponíveis (ordem decrescente)
    
    Returns:
        Lista com as moedas usadas
    """
    resultado = []
    
    
    for moeda in moedas:
        
        while valor >= moeda:
            resultado.append(moeda)
            valor -= moeda
    
    return resultado


# ALGORITMO 2: HUFFMAN CODING
class No:
    """Classe para representar um nó na árvore de Huffman"""
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.esquerda = None
        self.direita = None
    
    def __lt__(self, outro):
        return self.freq < outro.freq


def huffman_coding(texto):
    """
    Gera códigos de Huffman para compressão de texto.
    
    Args:
        texto: String a ser codificada
    
    Returns:
        Dicionário com os códigos para cada caractere
    """
    frequencias = Counter(texto)
    
    heap = [No(char, freq) for char, freq in frequencias.items()]
    heapq.heapify(heap)
    
    while len(heap) > 1:
        esq = heapq.heappop(heap)
        dir = heapq.heappop(heap)
        
        pai = No(None, esq.freq + dir.freq)
        pai.esquerda = esq
        pai.direita = dir
        
        heapq.heappush(heap, pai)
    
    codigos = {}
    
    def gerar_codigos(no, codigo_atual=""):
        if no is None:
            return
        
        if no.char is not None:
            codigos[no.char] = codigo_atual
            return
        
        gerar_codigos(no.esquerda, codigo_atual + "0")
        gerar_codigos(no.direita, codigo_atual + "1")
    
    if heap:
        gerar_codigos(heap[0])
    
    return codigos


# ALGORITMO 3: SELEÇÃO DE ATIVIDADES
def selecao_atividades(atividades):
    """
    Seleciona o máximo de atividades não sobrepostas.
    
    Args:
        atividades: Lista de tuplas (inicio, fim, nome)
    
    Returns:
        Lista de atividades selecionadas
    """
    atividades_ordenadas = sorted(atividades, key=lambda x: x[1])
    
    selecionadas = []
    ultimo_termino = 0
    
    for atividade in atividades_ordenadas:
        inicio, fim, nome = atividade
        
        if inicio >= ultimo_termino:
            selecionadas.append(atividade)
            ultimo_termino = fim
    
    return selecionadas



# FUNÇÕES DE TESTE DE DESEMPENHO
def testar_troco(tamanhos):
    """Testa o algoritmo de troco com diferentes tamanhos"""
    resultados = []
    
    for tamanho in tamanhos:
        valor = tamanho * 100
        
        inicio = time.perf_counter()
        algoritmo_troco(valor)
        fim = time.perf_counter()
        
        tempo = fim - inicio
        resultados.append((tamanho, tempo))
    
    return resultados


def testar_huffman(tamanhos):
    """Testa o algoritmo de Huffman com diferentes tamanhos"""
    resultados = []
    caracteres = "abcdefghijklmnopqrstuvwxyz "
    
    for tamanho in tamanhos:

        texto = ''.join(random.choices(caracteres, k=tamanho))
        
        inicio = time.perf_counter()
        huffman_coding(texto)
        fim = time.perf_counter()
        
        tempo = fim - inicio
        resultados.append((tamanho, tempo))
    
    return resultados


def testar_selecao_atividades(tamanhos):
    """Testa o algoritmo de seleção de atividades com diferentes tamanhos"""
    resultados = []
    
    for tamanho in tamanhos:
        atividades = []
        for i in range(tamanho):
            inicio = random.randint(0, 100)
            duracao = random.randint(1, 20)
            fim = inicio + duracao
            atividades.append((inicio, fim, f"A{i}"))
        
        inicio_teste = time.perf_counter()
        selecao_atividades(atividades)
        fim_teste = time.perf_counter()
        
        tempo = fim_teste - inicio_teste
        resultados.append((tamanho, tempo))
    
    return resultados



# EXECUÇÃO DOS TESTES
if __name__ == "__main__":
    tamanhos = [10, 50, 100, 200, 300, 400, 500, 600, 700, 800,
                900, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000,
                6000, 7000, 8000, 9000, 10000, 15000, 20000, 25000, 30000, 50000]
    
    print("Executando testes...")
    
    resultados_troco = testar_troco(tamanhos)
    resultados_huffman = testar_huffman(tamanhos)
    resultados_atividades = testar_selecao_atividades(tamanhos)
    
    print("\n=== ALGORITMO DE TROCO ===")
    print(f"{'Tamanho':<10} {'Tempo (s)':<15}")
    for tam, tempo in resultados_troco:
        print(f"{tam:<10} {tempo:<15.8f}")
    
    print("\n=== HUFFMAN CODING ===")
    print(f"{'Tamanho':<10} {'Tempo (s)':<15}")
    for tam, tempo in resultados_huffman:
        print(f"{tam:<10} {tempo:<15.8f}")
    
    print("\n=== SELEÇÃO DE ATIVIDADES ===")
    print(f"{'Tamanho':<10} {'Tempo (s)':<15}")
    for tam, tempo in resultados_atividades:
        print(f"{tam:<10} {tempo:<15.8f}")