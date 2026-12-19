from fastapi import APIRouter, Depends , HTTPException, status
from dependencies import get_session, token_access
from sqlalchemy.orm import Session
from models import Usuario, Pedido, ItemPedido
from sqlalchemy import select
from schemas import StatusSchema, PedidoResponse, AlterarQuantidadeSchema
from typing import List

router = APIRouter()


#✅ Atualizar status do pedido
@router.patch('/mudar_status/{pedido_id}', response_model= List[PedidoResponse])
def mudar_status(pedido_id, status_response: StatusSchema, session : Session = Depends(get_session), user : Usuario = Depends(token_access)):
    
    buscar_pedido = select(Pedido).where(Pedido.id == pedido_id)   
    pedido = session.scalars(buscar_pedido).first()

    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Pedido não encontrado!')

    if not user.admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Você não tem acesso a esse pedido!')

    if pedido.status == 'CANCELADO' or pedido.status == 'FINALIZADO':
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Você não pode alterar pedidos ja cancelado!')

    if pedido.status == 'FINALIZADO':
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Você não pode mudar um pedido ja finalizado!')

    if status_response.status == "PENDENTE" and pedido.status == "PENDENTE":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Pedido ja está PENDENTE!')

    if status_response.status == "FINALIZADO" and pedido.status == "FINALIZADO":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Pedido ja está FINALIZADO!')
     
    pedido.status = status_response.status
    session.commit()
    session.refresh(pedido)

    return pedido

#✅ Alterar quantidade
@router.patch('/alterar_quantidade/')
def alterar_quantidade(alterar_schema : AlterarQuantidadeSchema , session : Session = Depends(get_session), user : Usuario = Depends(token_access)):

    buscar_item = select(ItemPedido).where(ItemPedido.id == alterar_schema.id_item_pedido)
    item = session.scalars(buscar_item).first()

    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Item Pedido não encontrado!')

    buscar_pedido = select(Pedido).where(Pedido.id == item.pedido_id)
    pedido = session.scalars(buscar_pedido).first()

    if not user.admin and user.id != pedido.dono_pedido_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail= 'Você não tem acesso a esse pedido!')

    if pedido.status == 'CANCELADO' or pedido.status == 'FINALIZADO':
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Você não pode alterar um pedido que está cancelado ou finalizado!")

    diferenca = alterar_schema.quantidade_desejada - item.quantidade

    if diferenca > item.produto.quantidade_disponivel:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Quantidade indisponível!'
        )

    # Atualiza a quantidade do item e o estoque
    item.quantidade = alterar_schema.quantidade
    item.produto.quantidade_disponivel -= diferenca

    pedido.calcular_preco()
    session.commit()
    
    return {
        'mensagem': 'Quantidade atualizada com sucesso!',
        'quantidade': item.quantidade
    }

















#✅ Cancelar pedido
@router.patch('/cancelar/pedido')
def cancelar(session : Session = Depends(get_session), user : Usuario = Depends(token_access)):

    buscar_pedidos = select(Pedido).where(Pedido.dono_pedido_id == user.id, Pedido.status == 'PENDENTE')
    pedido = session.scalars(buscar_pedidos).first()

    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Você não tem pedidos para cancelar!')
    
    if not user.admin and user.id != pedido.dono_pedido_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Você não tem permissão para essa ação!')

    if pedido.status == "CANCELADO" or pedido.status == "FINALIZADO":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Pedido ja cancelado ou finalizado!')

    for c in pedido.itens:
        c.produto.quantidade_disponivel += c.quantidade

    pedido.status = "CANCELADO"
    session.commit()
    session.refresh(pedido)
    
    return {'mensagem':'Pedido cancelado com sucesso!'}

