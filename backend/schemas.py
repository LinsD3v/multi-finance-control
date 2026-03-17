from pydantic import BaseModel

class TransacaoCreate(BaseModel):
  user_id: int
  tipo: str
  valor: float
  descricao: str