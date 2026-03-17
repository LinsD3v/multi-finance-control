from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas
from sqlalchemy import func, case 

models.Base.metadata.create_all(bind=engine)

app = FastAPI(name="Finance API")

# ===== DB session =====
def get_db():
  db = SessionLocal()
  try: 
    yield db
  finally: 
    db.close()
    

# ===== Criar transação =====
@app.post("/transacao")
def criar_transacao(data: schemas.TransacaoCreate, db: Session = Depends(get_db)):
    transacao = models.Transacao(**data.dict())
    db.add(transacao)
    db.commit()
    db.refresh(transacao)
    return transacao

# ===== Listar =====
@app.get("/transacoes/{user_id}")
def listar(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.Transacao).filter_by(user_id=user_id).all()

# ===== Saldo =====
@app.get("/saldo/{user_id}")
def saldo(user_id: int, db: Session = Depends(get_db)):
    total = db.query(
        func.sum(
            case(
                (models.Transacao.tipo == "ganho", models.Transacao.valor),
                else_=-models.Transacao.valor
            )
        )
    ).filter(models.Transacao.user_id == user_id).scalar()

    return {"saldo": total or 0}