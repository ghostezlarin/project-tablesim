const modal = document.getElementById("modal");

document.getElementById("openModal").onclick = () => {
    modal.classList.add("active");
};

document.getElementById("closeModal").onclick = () => {
    modal.classList.remove("active");
};
