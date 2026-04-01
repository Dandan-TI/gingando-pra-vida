import bcrypt

# =========================
# CRIAR HASH DA SENHA
# =========================
def hash_senha(senha: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(senha.encode(), salt).decode()

# =========================
# VERIFICAR SENHA
# =========================
def verificar_senha(senha_digitada: str, senha_hash: str) -> bool:
    return bcrypt.checkpw(senha_digitada.encode(), senha_hash.encode())