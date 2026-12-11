const userName = sessionStorage.getItem("user_nome");
const userEmail = sessionStorage.getItem("user_email");

const buttonOut = document.getElementById('btn-out');

if (!userName){
    setTimeout(() => {window.location.replace('/front/login/login.html'); }, 2000);
}
 else{
    document.getElementById('name').textContent = userName;
    document.getElementById('email').textContent = userEmail;
}


buttonOut.addEventListener('click', () => {
    localStorage.removeItem("access-token");
    localStorage.removeItem("user_nome");
    localStorage.removeItem("email_user");


    window.location.replace('/front/login/login.html')
})