import json

aluno = {"nome": "Maria", "idade": 17, "turma": "3A"}

with open("aluno.txt", "w", encoding="utf-8") as arquivo:
    for chave, valor in aluno.items():
        arquivo.write(f"{chave}: {valor}\n")
print("[OK] Arquivo aluno.txt gravado.")

print("\nConteúdo de aluno.txt:")
with open("aluno.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())

with open("aluno.json", "w", encoding="utf-8") as arquivo:
    json.dump(aluno, arquivo, ensure_ascii=False, indent=4)
print("\n[OK] Arquivo aluno.json gravado.")

with open("aluno.json", "r", encoding="utf-8") as arquivo:
    aluno_lido = json.load(arquivo)
print("Dicionário lido do JSON:", aluno_lido)
print("Nome do aluno:", aluno_lido["nome"])
