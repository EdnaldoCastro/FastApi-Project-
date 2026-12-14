from fastapi import APIRouter, Depends , HTTPException, status
from dependencies import get_session, token_access
from sqlalchemy.orm import Session
from models import Usuario, Pedido,ItemPedido, Produto
from sqlalchemy import select
from schemas import Categoria,PedidosGetResponse, VisualizarResponse, CategoriaResponse
from typing import List

router = APIRouter()

#✅ Listar meus pedidos
@router.get('/visualizar/meus_pedidos', response_model=List[PedidosGetResponse])
def visualizar_pedido(session : Session = Depends(get_session), user : Usuario = Depends(token_access)):

    buscar_pedidos = select(Pedido).where(Pedido.dono_pedido_id == user.id, Pedido.status == 'PENDENTE')
    pedido = session.scalars(buscar_pedidos).all()
    
    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Você ainda não tem pedidos!')
    return pedido

#✅ Buscar um pedido específico
@router.get('/buscar/{pedido_id}', response_model=List[PedidosGetResponse])
def buscar_pedido_adm(pedido_id, session : Session = Depends(get_session), user : Usuario = Depends(token_access)):

    if not user.admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Você não tem permissão para essa ação!')

    buscar_pedidos = select(Pedido).where(Pedido.id == pedido_id)
    pedido = session.scalars(buscar_pedidos).first()
    
    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Pedido não existe!')
    
    return pedido


#✅ Visualizar itens do pedido
@router.get('/visualizar/itens_pedidos', response_model= List[VisualizarResponse])
def visualizar_itens(session: Session = Depends(get_session), user : Usuario = Depends(token_access)):

    pedido_select = select(Pedido).where(Pedido.dono_pedido_id == user.id, Pedido.status == "PENDENTE")
    pedido = session.scalars(pedido_select).all()

    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Você não tem pedido!')

    lista = []

    for pedidos in pedido:
        buscar_itens = select(ItemPedido).where(ItemPedido.pedido_id == pedidos.id)
        itens = session.scalars(buscar_itens).all()

        lista.extend(itens)

    if not lista:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Você ainda não pediu nada!')

    lista_itens = []

    for itens_product in lista:
        lista_itens.append({
            'dono_pedido':itens_product.pedido.usuario.nome,
            'produto':itens_product.produto.nome,
            'preco_unitario':itens_product.preco_pago,
            'quantidade':itens_product.quantidade,
            'total':itens_product.preco_pago * itens_product.quantidade 
            })

    return lista_itens

@router.get('/produtos/categoria', response_model = List[CategoriaResponse])
def produtos_categoria(categoria: Categoria,session: Session = Depends(get_session), user : Usuario = Depends(token_access)):

    usuario = select(Usuario).where(Usuario.id == user.id)
    buscar_user = session.scalars(usuario).first()

    if not buscar_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Usuário não encontrado!')
        
    categ = select(Produto).where(Produto.categoria == categoria)
    buscar = session.scalars(categ).all()

    if not buscar:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Categoria não encontrada!')

    return buscar



@router.get('/visualizar/produtos', response_model= List[CategoriaResponse])
def produto_all(session: Session = Depends(get_session), user : Usuario = Depends(token_access)):

    usuario = select(Usuario).where(Usuario.id == user.id)
    buscar_user = session.scalars(usuario).first()

    if not buscar_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Usuário não encontrado!')

    produto = select(Produto).where(Produto.quantidade_disponivel > 0)
    buscar = session.scalars(produto).all()

    return buscar