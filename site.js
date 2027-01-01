// Ano do rodapé
document.getElementById("ano").textContent = new Date().getFullYear();
// Seta de voltar ao topo: aparece depois de rolar a página
const seta = document.querySelector(".ao-topo");
const mostrarSeta = () => seta.classList.toggle("fora", scrollY < 300);
addEventListener("scroll", mostrarSeta, {passive: true});
mostrarSeta();
seta.addEventListener("click", ev => { ev.preventDefault(); scrollTo({top: 0}); });
