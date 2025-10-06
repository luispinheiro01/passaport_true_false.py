def validar_cpf(cpf):
    cpf = ''.join(c for c in cpf if c.isdigit())
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    for i in [9, 10]:
        soma = sum(int(cpf[j]) * (i + 1 - j) for j in range(i))
        digito = (soma * 10 % 11) % 10
        if digito != int(cpf[i]):
            return False

    return True

cpf_digitado = input("Digite o CPF (com ou sem pontos e traço): ")
if validar_cpf(cpf_digitado):
    print("✅ CPF válido!")
else:
    print("❌ CPF inválido.")