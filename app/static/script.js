const dialogBox = document.querySelector("#dialog-box");
const cancelBtn = document.getElementById("cancel-btn");
const closeBtn = document.querySelector("#close");
const confirmDeleteBtn = document.querySelector("#confirm-delete-btn");
let url = '';

function confirmDeletion(link){
    url = link;
    dialogBox.style.display = 'flex';
}

confirmDeleteBtn.addEventListener('click',()=>{
    window.location.href = url;
})

cancelBtn.addEventListener('click',()=>{
    dialogBox.style.display = 'none';
})

closeBtn.addEventListener('click',()=>{
    dialogBox.style.display = 'none';
})

document.addEventListener('click',(event)=>{
    if(event.target == dialogBox){
        dialogBox.style.display = 'none';
    }
})
