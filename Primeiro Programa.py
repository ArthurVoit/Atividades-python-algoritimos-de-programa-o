# BREAK: interrompe imediatamente a estrutura de repetição.
print("--- Exemplo com BREAK ---")

limite = 6

for numero in range(1, limite):
    if numero == 4:
        print(f"{numero}: condição de parada encontrada.")
        break
    print(f"Número: {numero}")

print("O programa continuou após o loop.")