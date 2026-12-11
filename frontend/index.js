const token = sessionStorage.getItem('access-token');

if (token){
    setTimeout(() => { window.location.replace('/front/home/home.html');}, 1000);
} else {
    setTimeout(() => {window.location.replace('/front/login/login.html');}, 1000)
}
