from flask import Flask
from flask_cors import CORS
from .db import Base, engine, SessionLocal

def create_app():
    app = Flask(__name__)
    CORS(app)

    # cria tabelas se não existirem
    Base.metadata.create_all(bind=engine)

    # registra blueprints
    from .routes.funcionarios import bp as funcionarios_bp
    app.register_blueprint(funcionarios_bp, url_prefix="/api/funcionarios")

    @app.teardown_appcontext
    def remove_session(exc=None):
        # garante que a sessão seja limpada a cada request
        try:
            SessionLocal.remove()
        except Exception:
            pass
        return exc

    # healthcheck
    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app
