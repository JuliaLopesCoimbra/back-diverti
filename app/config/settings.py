import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # ===== APP =====
    APP_NAME: str = "MyApp"
    ENV: str = "development"
    DEBUG: bool = True

    # ===== DATABASE =====
    AUTH_DATABASE_URL: str
    ADMIN_DATABASE_URL: Optional[str] = None
    INTERACTION_DATABASE_URL: Optional[str] = None
    ROULETTE_DATABASE_URL: Optional[str] = None
    NOTIFICATIONS_DATABASE_URL: Optional[str] = None

    # ===== JWT =====
    JWT_SECRET: str
    JWT_REFRESH_SECRET: str

    # ===== FRONTEND URL =====
    FRONTEND_URL: str = "https://n1app.com.br"

    # ===== SMTP =====
    SMTP_HOST: str
    SMTP_PORT: int = 587
    SMTP_USER: str
    SMTP_PASSWORD: str
    SMTP_TLS: bool = True
    MAIL_FROM: str = "no-reply@meusite.com"

    # ===== GOOGLE =====
    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str
    GOOGLE_REDIRECT_URI: str

    # ===== FACEBOOK =====
    FB_CLIENT_ID: str
    FB_CLIENT_SECRET: str
    FB_REDIRECT_URI: str

    # ===== AWS GERAL (Bucket Principal) =====
    AWS_ACCESS_KEY: str
    AWS_SECRET_KEY: str
    AWS_REGION: str
    AWS_BUCKET: str
    AWS_CLOUDFRONT_DOMAIN: str
    AWS_CLOUDFRONT_DOMAIN_REKO: str
    
    CLOUDFRONT_PUBLIC_KEY_ID: str
    CLOUDFRONT_PRIVATE_KEY_PATH: str = ""  # caminho do .pem (Docker); na Vercel use CLOUDFRONT_PRIVATE_KEY
    CLOUDFRONT_PRIVATE_KEY: Optional[str] = None  # conteudo do .pem (aceita \n literal)
    
    # ===== UPLOAD LIMITS =====
    MAX_FILE_SIZE_MB: int = 20  # Aumentar de 10 para 20 MB
    MAX_TOTAL_SIZE_MB: int = 100  # Aumentar de 50 para 100 MB
    
    # ===== AWS REKOGNITION (Bucket da AI) =====
    REKOGNITION_REGION: str = "us-east-2"  # Ohio - padrão
    REKOGNITION_BUCKET: Optional[str] = None  # Se None, usa AWS_BUCKET
    S3_FOLDER: str = "rostos/"  # Pasta das imagens para indexar
    REKOGNITION_COLLECTION: str = "meu_banco_de_rostos"  # Nome da coleção
    # Credenciais próprias do Rekognition/S3 da AI (se None, usa AWS_ACCESS_KEY/AWS_SECRET_KEY)
    REKOGNITION_ACCESS_KEY: Optional[str] = None
    REKOGNITION_SECRET_KEY: Optional[str] = None
    # Modo "bucket externo": se definido, as fotos ficam no REKOGNITION_BUCKET neste layout
    # (ex.: "photos/original/{id}.jpg", onde {id} = ExternalImageId), são servidas por URL
    # pré-assinada do S3 e a busca usa sempre REKOGNITION_COLLECTION.
    REKOGNITION_PHOTO_KEY_TEMPLATE: Optional[str] = None
    REKOGNITION_THUMB_KEY_TEMPLATE: Optional[str] = None  # ex.: "photos/thumb/{id}.jpg"
    PRESIGNED_URL_EXPIRES_SECONDS: int = 3600
    # Padrões da busca por selfie (usados quando o cliente não envia os valores)
    SEARCH_DEFAULT_THRESHOLD: float = 70.0
    SEARCH_MAX_FACES: int = 100

    # ===== WEB PUSH (VAPID) =====
    VAPID_PRIVATE_KEY: Optional[str] = None  # Chave privada para enviar push (pywebpush)
    VAPID_PUBLIC_KEY: Optional[str] = None   # Chave pública para o frontend inscrever o navegador

    # ===== REDIS =====
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: Optional[str] = None
    REDIS_URL: Optional[str] = None  # Se fornecido, usa esta URL completa
    REDIS_CACHE_TTL: int = 3600  # TTL padrão em segundos (1 hora)

    # ===== SERVERLESS (Vercel) =====
    RUN_MIGRATIONS_ON_STARTUP: bool = True  # na Vercel: false (create_all/seed a cada cold start e lento)
    CELERY_ENABLED: bool = True  # false = tarefas rodam na hora, dentro da requisicao (sem worker)
    DB_POOL_SIZE: int = 1000  # teto do pool por banco; na Vercel use 2
    DB_MAX_OVERFLOW: int = 1000  # na Vercel use 3

    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"

# A Vercel reserva os nomes AWS_ACCESS_KEY / AWS_SECRET_KEY: la as chaves vem como APP_AWS_ACCESS_KEY / APP_AWS_SECRET_KEY.
for _novo, _antigo in (("APP_AWS_ACCESS_KEY", "AWS_ACCESS_KEY"), ("APP_AWS_SECRET_KEY", "AWS_SECRET_KEY")):
    if _novo in os.environ and _antigo not in os.environ:
        os.environ[_antigo] = os.environ[_novo]

settings = Settings()

