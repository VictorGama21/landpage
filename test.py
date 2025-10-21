import psycopg2
from psycopg2.extras import execute_values
import bcrypt

# ==== CONFIG Railway ====
DB_HOST = "crossover.proxy.rlwy.net"
DB_PORT = "36515"
DB_NAME = "railway"
DB_USER = "postgres"
DB_PASS = "GmKExDIiaiSxHmAkNUaeaAtVvGZfkEkb"

# Use {bcrypt} se o Spring usa DelegatingPasswordEncoder
USE_BCRYPT_PREFIX = True

# (email, senha_plana, full_name, role_group, enabled)
usuarios_raw = [
    ("admin@teste.com",   "123456", "Admin Master",   "SUPER",  True),
    ("gerente@teste.com", "123456", "Gerente Loja",   "ADMIN",  True),
    ("cliente@teste.com", "123456", "Operador Loja",  "LOJA",   True),
]

def hash_bcrypt(plain: str) -> str:
    hashed = bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt())
    h = hashed.decode("utf-8")
    return f"{{bcrypt}}{h}" if USE_BCRYPT_PREFIX else h

def main():
    usuarios = []
    for email, senha, full_name, role_group, enabled in usuarios_raw:
        usuarios.append((
            full_name,
            email,
            hash_bcrypt(senha),
            role_group,
            enabled
        ))

    try:
        conn = psycopg2.connect(
            host=DB_HOST, port=DB_PORT, dbname=DB_NAME,
            user=DB_USER, password=DB_PASS, sslmode="require"
        )
        cur = conn.cursor()

        # Garante UNIQUE em email (só para o caso de o índice/constraint não existir)
        cur.execute("""
            DO $$
            BEGIN
                IF NOT EXISTS (
                    SELECT 1 FROM pg_constraint
                    WHERE conname = 'users_email_key'
                ) THEN
                    ALTER TABLE users
                    ADD CONSTRAINT users_email_key UNIQUE (email);
                END IF;
            END $$;
        """)

        insert_sql = """
            INSERT INTO users (full_name, email, password, role_group, enabled)
            VALUES %s
            ON CONFLICT (email) DO NOTHING
        """
        execute_values(cur, insert_sql, usuarios)

        conn.commit()

        cur.execute("SELECT id, full_name, email, role_group, enabled FROM users ORDER BY id;")
        for row in cur.fetchall():
            print(row)

        cur.close()
        conn.close()
        print("✅ Usuários criados com sucesso!")
    except Exception as e:
        print("❌ Erro:", e)

if __name__ == "__main__":
    main()
