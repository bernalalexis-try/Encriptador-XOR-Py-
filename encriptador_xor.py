import base64

def xor(texto, clave):
    return bytes(t ^ clave[i % len(clave)] for i, t in enumerate(texto))

def cifrar(texto, clave):
    resultado = xor(texto.encode(), clave.encode())
    return base64.b64encode(resultado).decode()

def descifrar(texto_cifrado, clave):
    datos = base64.b64decode(texto_cifrado)
    return xor(datos, clave.encode()).decode()

if __name__ == "__main__":
    modo = input("¿Cifrar o descifrar? (c/d): ").lower()
    clave = input("Clave: ")

    if modo == "c":
        texto = input("Texto: ")
        print(cifrar(texto, clave))
    else:
        texto = input("Texto cifrado: ")
        print(descifrar(texto, clave))
