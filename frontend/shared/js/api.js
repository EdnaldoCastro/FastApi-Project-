// Criar pedido
async function criarPedido() {
    
    const token = sessionStorage.getItem('access-token');

    if (!token){
        window.location.replace('/front/login/login.html')
    }

    const dados = {
        produto_id: 1,
        quantidade: 2,
        observacao: 'Funcio'
    } 
    
    const response = await fetch('/order/adicionar_itens/',{
        method: 'POST',
        headers: {Authorization: `Bearer ${token}`, 'Content-type': 'Application/json'},
        body: JSON.stringify(dados) 

    })

    const resposta = await response.json()


    if (!response.ok){
        document.getElementById('aviso').textContent = resposta.detail;   
        return;
    }   

    return resposta

}




// Listar pedidos atuais mostrando o id 

// Adicionar um produto à um item pedido

// Remover um item de um pedido

// Alterar a quantidade de um produto em um pedido



// Listar produtos 
async function ListarProdutosResponse() {
    
    const token = sessionStorage.getItem('access-token');

    if (!token){  
        window.location.replace('/front/login/login.html');
        return;
    } 

    const response = await fetch('/order/visualizar/produtos', {
        method: "GET",
        headers: {Authorization: `Bearer ${token}`}
    })

    if (!response.ok){
        return null
    }

    return await response.json();
};
