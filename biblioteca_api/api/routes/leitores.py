from fastapi import APIRouter
from schemas.leitor import LeitorCreate, LeitorOut
from service.biblioteca_service import criar_leitor, listar_leitores
router = APIRouter (prefix="/leitores",tags=["Leitores"])
@router.get("",response_model=LeitorOut)
def post_leitor(data: LeitorOut):
    return criar_leitor(data)