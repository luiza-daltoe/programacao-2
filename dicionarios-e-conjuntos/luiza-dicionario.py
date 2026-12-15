
def controle_estoque():
    print("========== ESTOQUE DA PAPELARIA ==========")

    
    estoque = {"lápis": 50, "caneta": 30, "borracha": 20}
    print("Estoque inicial:", estoque)

    
    estoque["caderno"] = 15   
    estoque["caneta"] = 45    
    print("Estoque atualizado:", estoque)

    
    produto = input("Digite o nome de um produto para consultar: ").strip().lower()
    if produto in estoque:
        print(f"[OK] Há {estoque[produto]} unidades de {produto}.")
    else:
        print(f"[ERRO] O produto '{produto}' não foi encontrado.")

    removido = estoque.pop("borracha")
    print(f"[OK] Produto 'borracha' removido. Quantidade removida: {removido}")

    
    print("----- Relatório final -----")
    for nome, quantidade in estoque.items():
        print(f"{nome}: {quantidade}")
    print(f"Total de itens em estoque: {sum(estoque.values())}")
    print()


turma = []


def buscar_aluno(matricula):
    """Devolve o dicionário do aluno ou None se não existir."""
    for aluno in turma:
        if aluno["matricula"] == matricula:
            return aluno
    return None


def mostrar_aluno(aluno):
    print(f"Matrícula: {aluno['matricula']} | Nome: {aluno['nome']} | "
          f"Idade: {aluno['idade']} | Curso: {aluno['curso']} | "
          f"Módulo: {aluno['modulo']} | Matéria preferida: {aluno['materia']}")


def cadastrar():
    matricula = input("Matrícula: ")
    if buscar_aluno(matricula) is not None:
        print("[ERRO] Já existe um aluno com essa matrícula.")
        return
    aluno = {
        "matricula": matricula,
        "nome": input("Nome: "),
        "idade": int(input("Idade: ")),
        "curso": input("Curso (sigla): ").upper(),
        "modulo": int(input("Módulo (1 a 8): ")),
        "materia": input("Matéria preferida: "),
    }
    turma.append(aluno)
    print("[OK] Aluno cadastrado com sucesso!")


def consultar():
    aluno = buscar_aluno(input("Matrícula do aluno: "))
    if aluno is None:
        print("[ERRO] Aluno não encontrado.")
    else:
        mostrar_aluno(aluno)


def atualizar():
    aluno = buscar_aluno(input("Matrícula do aluno: "))
    if aluno is None:
        print("[ERRO] Aluno não encontrado.")
        return
    print("Digite os novos dados:")
    aluno["nome"] = input("Nome: ")
    aluno["idade"] = int(input("Idade: "))
    aluno["curso"] = input("Curso (sigla): ").upper()
    aluno["modulo"] = int(input("Módulo (1 a 8): "))
    aluno["materia"] = input("Matéria preferida: ")
    print("[OK] Dados atualizados!")


def excluir():
    aluno = buscar_aluno(input("Matrícula do aluno: "))
    if aluno is None:
        print("[ERRO] Aluno não encontrado.")
    else:
        turma.remove(aluno)
        print(f"[OK] Aluno {aluno['nome']} excluído.")


def listar():
    if len(turma) == 0:
        print("[AVISO] A turma está vazia.")
        return
    print("Ordenar por: 1 - Nome | 2 - Idade | 3 - Módulo")
    criterio = input("Escolha: ")
    chaves = {"1": "nome", "2": "idade", "3": "modulo"}
    chave = chaves.get(criterio, "nome")
    for aluno in sorted(turma, key=lambda a: a[chave]):
        mostrar_aluno(aluno)


def resumir():
    if len(turma) == 0:
        print("[AVISO] A turma está vazia.")
        return
    media = sum(a["idade"] for a in turma) / len(turma)
    mais_novo = min(turma, key=lambda a: a["idade"])
    mais_velho = max(turma, key=lambda a: a["idade"])

    por_modulo = {}
    for aluno in turma:
        modulo = aluno["modulo"]
        por_modulo[modulo] = por_modulo.get(modulo, 0) + 1

    print(f"Total de alunos: {len(turma)}")
    print(f"Média de idade: {media:.1f}")
    print(f"Mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")
    print("Alunos por módulo:")
    for modulo in sorted(por_modulo):
        print(f"  Módulo {modulo}: {por_modulo[modulo]}")


def menu_turma():
    opcoes = {
        "1": cadastrar,
        "2": consultar,
        "3": atualizar,
        "4": excluir,
        "5": listar,
        "6": resumir,
    }
    while True:
        print("\n========== GERENCIADOR DE TURMA ==========")
        print("1 - Cadastrar")
        print("2 - Consultar")
        print("3 - Atualizar")
        print("4 - Excluir")
        print("5 - Listar")
        print("6 - Resumo da turma")
        print("0 - Sair")
        opcao = input("Opção: ")
        if opcao == "0":
            print("[OK] Programa encerrado.")
            break
        elif opcao in opcoes:
            opcoes[opcao]()
        else:
            print("[AVISO] Opção inválida.")


if __name__ == "__main__":
    controle_estoque()
    menu_turma()
