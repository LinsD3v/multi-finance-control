from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from datetime import datetime
from database import Base 

class User(Base):
  __tablename__ = "users"
  
  id = Column(Integer, primary_key=True, index=True)
  nome = Column(String)
  
class Transacao(Base):
  __tablename__ = "transacoes"
  
  id = Column(Integer, primary_key=True, index=True)
  user_id = Column(Integer, ForeignKey("users.id"))
  tipo = Column(String)
  valor = Column(Float)
  descricao = Column(String)
  data = Column(DateTime, default=datetime.utcnow)