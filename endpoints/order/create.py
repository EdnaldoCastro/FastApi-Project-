from fastapi import APIRouter, Depends , HTTPException, status
from dependencies import get_session, token_access
from sqlalchemy.orm import Session
from models import Usuario, Pedido, ItemPedido, Produto
from decimal import Decimal
from sqlalchemy import select
from schemas import ItemPedidoSchema,  ResponseItemPedido

router = APIRouter()
            
#✅ Adicionar item ao pedido
@router.post('/adicionar_itens/', response_model=ResponseItemPedido)
def add_itens(item_schema : ItemPedidoSchema, user : Usuario = Depends(token_access), session : Session = Depends(get_session)):

    pedido = select(Pedido).where(Pedido.dono_pedido_id == user.id, Pedido.status == 'PENDENTE')
    pedido_filtrado = session.scalars(pedido).first()

    if pedido_filtrado is None:
        pedido_filtrado = Pedido(
            dono_pedido_id = user.id,
            status = "PENDENTE",
            preco_total = Decimal("0.00"),
        )

        session.add(pedido_filtrado)
        session.commit()
        session.refresh(pedido_filtrado)

    produto = select(Produto).where(Produto.id == item_schema.produto_id)
    filtrar_produto = session.scalars(produto).first()

    if item_schema.quantidade <= 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Quantidade menor que 0 é inválida!')
    
    if not filtrar_produto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Produto não encontrado!')

    if item_schema.quantidade > filtrar_produto.quantidade_disponivel:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Quantidade indisponível!')
    
    item_pedido = ItemPedido(
        pedido_id = pedido_filtrado.id,
        produto_id = item_schema.produto_id,
        quantidade = item_schema.quantidade,
        preco_pago = filtrar_produto.preco_unitario,
        observacao =  item_schema.observacao
    )

    session.add(item_pedido)
    filtrar_produto.quantidade_disponivel -= item_schema.quantidade
    pedido_filtrado.calcular_preco()
    session.commit()
    session.refresh(item_pedido)

    
    return {
        "produto_nome" : item_pedido.produto.nome,
        "quantidade" : item_pedido.quantidade,
        "total": item_pedido.quantidade * item_pedido.preco_pago,
        "observacao" : item_pedido.observacao, 
        "user": item_pedido.pedido.usuario.nome
    }