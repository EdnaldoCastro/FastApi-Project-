const formulario = document.getElementById('form-conta');

const mensagem = document.getElementById('mensagem');

const loginButton = document.getElementById('click');

const tituloMensagem = document.getElementById('titulo');

loginButton.addEventListener('click', function(){
    window.location.replace('/front/login/login.html');

})



formulario.addEventListener('submit', async function(event) {
    event.preventDefault();

    const nomeDigitado = document.getElementById('name').value;
    const emailDigitado = document.getElementById('email').value;
    const senhaDigitada = document.getElementById('password').value;

    const dados = {
        nome: nomeDigitado,
        email: emailDigitado,
        senha: senhaDigitada
    };
     try{

        const response = await fetch("/auth/criar_conta", {
            method: "POST",
            headers: {"Content-Type":"application/json"},
            body: JSON.stringify(dados)

        })

        const resposta = await response.json();



        if (response.ok){
        
            // Quando o usuário tem sucesso na criação de conta ele vai fazer login para ativar o Token!            

            mensagem.textContent = resposta.mensagem;
            mensagem.style.color = 'black';
            tituloMensagem.textContent = 'Faça login para acessar!'
        
             setTimeout(() => {window.location.replace('/front/login/login.html'); }, 2000);
            
        }

        else if (response.status ==400){
            mensagem.textContent = resposta.detail;
        }
        else{
            mensagem.textContent = 'Ocorreu um erro inesperado!'
        }


     }  catch (e){
        alert(`Erro do tipo ${e}`);
     } 
});
