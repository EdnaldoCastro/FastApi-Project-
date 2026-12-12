const form = document.getElementById('form-login');
const mensagem = document.getElementById('mensagem');

const criarConta = document.getElementById('btn-criar-conta');

criarConta.addEventListener('click', function(){
    window.location.replace('/front/criar_conta/criar_conta.html');
})


form.addEventListener('submit', async function(evento) {
    evento.preventDefault();

    const emailDigitado = document.getElementById("email").value;
    const senhaDigitado = document.getElementById("senha").value;
    
    const dadosLogin = {
        email: emailDigitado,
        senha: senhaDigitado
    }

    try{
        const response = await fetch("/auth/login", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(dadosLogin)
        });


        if (response.status == 401){
            mensagem.textContent = "Email ou senha inválidos!";
            return; 
        }  

        if (response.status ==  500){
            mensagem.textContent = "Erro no servidor interno!";
            return; 
        }  

        if (!response.ok){
            mensagem.textContent = 'Não foi possível realizar o login!';
            return;
        }
        
        const dados = await response.json();

        sessionStorage.setItem("access-token", dados.access_token);
        sessionStorage.setItem("user_nome", dados.user_name);
        sessionStorage.setItem("email_user", dados.user_email);

        window.location.replace("/front/home/home.html");
        

       } catch{
        mensagem.textContent = "Erro no servidor!";
    }
})