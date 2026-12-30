const nome = sessionStorage.getItem('user_nome');
const email = sessionStorage.getItem('user_email');
const token = sessionStorage.getItem('access-token');

const btnOut = document.getElementById('button-out');

if (!token){
    window.location.replace('/front/login/login');
}else{
    document.getElementById('name-user').textContent = nome
    document.getElementById('email-user').textContent = email
}

btnOut.addEventListener('click', () =>{

    sessionStorage.removeItem('user_nome')
    sessionStorage.removeItem('user_email')
    sessionStorage.removeItem('access-token')

    window.location.replace('/front/login/login.html')
})


// Listar Produtos
const btnListarProdutos = document.getElementById('btn-listar-produto')
btnListarProdutos.addEventListener('click', async () => {

    const produtos = await ListarProdutosResponse()

    console.log(produtos)

})


// Adicionar itens
const btnAdicionarProduto = document.getElementById('adicionar-produto')
btnAdicionarProduto.addEventListener('click', async()=>{
    const adicionarProduto = await criarPedido()
    console.log(adicionarProduto)
    
})