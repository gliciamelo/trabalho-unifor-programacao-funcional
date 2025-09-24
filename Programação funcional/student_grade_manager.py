# student_grade_manager.py
# Programa para gerenciamento de notas de alunos usando conceitos de programação funcional.

# Importações necessárias
from functools import reduce
import sys

# Função de alta ordem: aplica uma função de redução a uma lista de notas
def calcular_estatistica(notas, funcao_reducao):
    """
    Função de alta ordem que recebe uma lista de notas e uma função de redução.
    Exemplo de uso: calcular média, soma, etc.
    """
    if not notas:
        return 0
    return funcao_reducao(notas)

# Closure: Função que retorna uma função de verificação de aprovação com limiar configurável
def criar_verificador_aprovacao(limiar):
    """
    Cria uma closure para verificar se a média de um aluno é maior ou igual ao limiar.
    """
    def verificar_aprovacao(aluno):
        media = calcular_estatistica(aluno['notas'], lambda ns: reduce(lambda x, y: x + y, ns) / len(ns) if ns else 0)
        return media >= limiar
    return verificar_aprovacao

# Lista de alunos (estrutura de dados principal)
alunos = []

# Função para adicionar aluno
def adicionar_aluno(nome, notas):
    """
    Adiciona um aluno à lista.
    """
    alunos.append({'nome': nome, 'notas': notas})

# List comprehension: Filtrar alunos aprovados
def filtrar_aprovados(limiar=6.0):
    """
    Usa list comprehension para filtrar alunos aprovados com base no limiar.
    """
    verificador = criar_verificador_aprovacao(limiar)
    return [aluno for aluno in alunos if verificador(aluno)]

# Lambda: Usada para ordenar alunos por média
def ordenar_por_media():
    """
    Ordena alunos por média usando lambda como chave.
    """
    return sorted(alunos, key=lambda a: calcular_estatistica(a['notas'], lambda ns: reduce(lambda x, y: x + y, ns) / len(ns) if ns else 0), reverse=True)

# Função principal para executar o programa
def main():
    # Exemplo de uso
    adicionar_aluno("Aluno1", [7.5, 8.0, 6.5])
    adicionar_aluno("Aluno2", [5.0, 4.5, 6.0])
    adicionar_aluno("Aluno3", [9.0, 8.5, 9.5])
    
    print("Alunos ordenados por média:")
    for aluno in ordenar_por_media():
        media = calcular_estatistica(aluno['notas'], lambda ns: reduce(lambda x, y: x + y, ns) / len(ns) if ns else 0)
        print(f"{aluno['nome']}: Média {media:.2f}")
    
    print("\nAlunos aprovados (média >= 6.0):")
    for aluno in filtrar_aprovados():
        print(aluno['nome'])

# Casos de teste
def testes():
    # Limpar lista de alunos para testes
    global alunos
    alunos = []
    
    # Teste 1: Adicionar aluno e calcular média
    adicionar_aluno("Teste1", [10, 10])
    media = calcular_estatistica(alunos[0]['notas'], lambda ns: reduce(lambda x, y: x + y, ns) / len(ns))
    assert media == 10, f"Erro: Média esperada 10, obtida {media}"
    
    # Teste 2: Filtrar aprovados
    adicionar_aluno("Teste2", [5, 5])
    aprovados = filtrar_aprovados(6.0)
    assert len(aprovados) == 1, f"Erro: Esperado 1 aprovado, obtido {len(aprovados)}"
    assert aprovados[0]['nome'] == "Teste1", "Erro: Aluno errado filtrado"
    
    # Teste 3: Ordenar por média
    ordenados = ordenar_por_media()
    assert ordenados[0]['nome'] == "Teste1", "Erro: Ordenação incorreta"
    
    # Teste 4: Closure
    verificador_baixo = criar_verificador_aprovacao(5.0)
    assert verificador_baixo(alunos[1]) is True, "Erro: Closure não funcionou corretamente"
    
    print("Todos os testes passaram!")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        testes()
    else:
        main()