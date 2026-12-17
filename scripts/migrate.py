"""Cria as tabelas e o admin inicial. Rode a cada deploy (na Vercel a API sobe sem fazer isso).

    python -m scripts.migrate
"""

from app.config.auth_db import SessionLocal
from app.core.seed.admin_seed import seed_admin
from app.main import init_db

if __name__ == "__main__":
    init_db()
    db = SessionLocal()
    try:
        seed_admin(db)
    finally:
        db.close()
    print("Migracao concluida.")
