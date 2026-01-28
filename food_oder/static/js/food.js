
let i = 0;

function changeImage() {
    const img = document.getElementById("placeat");
    img.src = Images[i];  // uses correct static path
    i = (i + 1) % Images.length;
}
setInterval(changeImage, 1500);


function addCart(btn){
    btn.style.display="none";
    btn.nextElementSibling.style.display="flex";
}
function increase(btn){
    let qty = btn.previousElementSibling;
    qty.innerText = parseInt(qty.innerText) + 1;
}
function decrease(btn){
    let qty = btn.nextElementSibling;
    let val = parseInt(qty.innerText);
    if(val > 1){
        qty.innerText = val - 1;
    }
}

