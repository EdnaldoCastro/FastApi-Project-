const token = sessionStorage.getItem('access-token');
const nome = sessionStorage.getItem('user_nome');
const email = sessionStorage.getItem('email_user');

const btnOut = document.getElementById('button-out');

if (!token){
    window.location.replace('/front/login/login.html');   
} else{
    document.getElementById('name-user').textContent = nome
    document.getElementById('email-user').textContent = email
}

btnOut.addEventListener('click', () => {
    sessionStorage.removeItem('access-token');
    sessionStorage.removeItem('user_nome');
    sessionStorage.removeItem('email_user');

    window.location.replace('/front/login/login.html')
})