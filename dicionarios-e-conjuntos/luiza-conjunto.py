
turma = [
    {"matricula": "123", "nome": "Ana",    "curso": "TDS", "materia": "Matemática"},
    {"matricula": "456", "nome": "Bia",  "curso": "TDS", "materia": "História"},
    {"matricula": "789", "nome": "Caio",  "curso": "SER", "materia": "Programação"},
    {"matricula": "101", "nome": "Daniel", "curso": "SER", "materia": "Matemática"},
]
cursos = set()
for aluno in turma:
    cursos.add(aluno["curso"])
print("Cursos da turma:", cursos)

materias = set()
for aluno in turma:
    materias.add(aluno["materia"])
print("Matérias preferidas:", materias)

materias.discard("História")
print("Matérias depois do discard:", materias)


materias_escola = {"Matemática", "Português", "Programação", "Física"}
print("\nMatérias da escola:", materias_escola)
print("União (|):", materias | materias_escola)
print("Interseção (&):", materias & materias_escola)
print("Diferença (escola - preferidas):", materias_escola - materias)
