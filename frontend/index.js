const token = sessionStorage.getItem('access-token');

function verificarUsuario() {
    
    if (token){
        window.location.replace('/front/home/home.html');
    } else {
        window.location.replace('/front/login/login.html'); 
    }  

}

verificarUsuario()