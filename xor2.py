hexadecimal = "73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d"

dados = bytes.fromhex(hexadecimal)

print(dados)

for chave in range(256):

    resultado = bytes(b ^ chave for b in dados)

    if all(32 <= c <= 126 for c in resultado):

        print("Chave:", chave)
        print("Mensagem:", resultado.decode())
