#CHAVE1=a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313
#CHAVE2 ^ CHAVE1 = 37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e
#CHAVE2 ^ CHAVE3 = c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1
#FLAG ^ CHAVE1 ^ CHAVE3 ^ CHAVE2 = 04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf

chave1= bytes.fromhex("a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313")
resultado1= bytes.fromhex("37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e")
resultado2= bytes.fromhex("c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1")
resultado3= bytes.fromhex("04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf")

def xor_bytes(a,b):
    return bytes(x ^ y for x,y in zip(a,b))

chave2 = xor_bytes(resultado1,chave1)
chave3 = xor_bytes(resultado2,chave2)
flag = xor_bytes(resultado3, chave1)
flag = xor_bytes(flag, chave3)
flag = xor_bytes(flag, chave2)
print(flag)
print(flag.decode())
