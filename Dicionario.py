academico1 = {
    "nome": "Ana",
    "idade": 20,
    "curso": "Sistemas da Informação",
}
academico2 = {
    "nome": "Maria",
    "idade": 22,
    "curso": "Engenharia de Software",
}


def exibir_academico(label, dados):
    print(f"{label}:")
    for campo, valor in dados.items():
        print(f"- {campo}: {valor}")


exibir_academico("Academico 1", academico1)
exibir_academico("Academico 2", academico2)

print("\nConsultas:")
print("Nome de Ana:", academico1.get("nome"))
print("Chaves:", list(academico1.keys()))
print("Valores:", list(academico1.values()))
print("Itens:", list(academico1.items()))

academico1.update({"idade": 21, "semestre": 3})
academico1.setdefault("turno", "Noturno")
print("\nDepois das atualizações:", academico1)

academico1.pop("semestre")
academico1.popitem()
print("Depois das remoções:", academico1)

copia = academico1.copy()
copia["nome"] = "Ana Silva"
print("Cópia modificada:", copia)

novo_dicionario = dict.fromkeys(["nome", "idade", "curso"], "Não informado")
print("Novo dicionário:", novo_dicionario)