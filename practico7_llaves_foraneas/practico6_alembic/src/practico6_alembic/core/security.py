import bcrypt
# bcrypt para genera un hash irreversible y corroborar si la contrasenia coincide con ese hash.
# de esta manera la contrasenia se puede corroborar sin desencriptarla, evitando fallas de seguridad.



# encriptar:
def get_hashed_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    # encode() convierte texto en bytes.
    # utf-8 es el sistema de codificacion a bytes por defecto, porque bcrypt no puede recibe str.
    salt = bcrypt.gensalt()
    # salt es sal, sirve para generar unas letras aleatorias, haciendola aun mas aleatoria y
    # evitando que dos contrasenias iguales generen el mismo hash.
    return bcrypt.hashpw(password_bytes, salt).decode("utf-8")
    # hashpw genera el hash mezclando la contrasenia en bytes y la sal.
    # decode() convierte bytes en texto.

# desencriptar:
def verify_password(plain_password: str, hashed_password: str) -> bool: # plain = simple/puro
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    ) # checkpw() verifica una contrasenia encriptada, recibiendo como argumento la contrasenia limpia y la hasheada







