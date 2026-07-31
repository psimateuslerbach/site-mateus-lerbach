// Assim que o WhatsApp profissional estiver pronto, coloque o número aqui
// no formato DDI+DDD+número, sem espaços ou símbolos. Ex: "5561999998888"
const WHATSAPP_NUMBER = "5561981907881";

document.getElementById("year").textContent = new Date().getFullYear();

// Menu mobile
const navToggle = document.getElementById("navToggle");
const navLinks = document.getElementById("navLinks");

navToggle.addEventListener("click", () => {
  const isOpen = navLinks.classList.toggle("is-open");
  navToggle.setAttribute("aria-expanded", isOpen);
});

navLinks.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    navLinks.classList.remove("is-open");
    navToggle.setAttribute("aria-expanded", "false");
  });
});

// Botões de WhatsApp (só aparecem se o número estiver configurado acima)
if (WHATSAPP_NUMBER) {
  const whatsappUrl = `https://wa.me/${WHATSAPP_NUMBER}`;
  document.querySelectorAll(".js-whatsapp-link").forEach((link) => {
    link.href = whatsappUrl;
  });
  document.querySelectorAll(".js-whatsapp-show").forEach((el) => {
    el.hidden = false;
  });
}

// Formulário de contato -> abre o app de e-mail com a mensagem preenchida
const contactForm = document.getElementById("contactForm");
contactForm.addEventListener("submit", (event) => {
  event.preventDefault();

  const name = document.getElementById("name").value.trim();
  const email = document.getElementById("email").value.trim();
  const message = document.getElementById("message").value.trim();

  const subject = `Contato pelo site - ${name}`;
  const body = `${message}\n\n---\nNome: ${name}\nE-mail para retorno: ${email}`;

  const mailtoLink = `mailto:lerbachmateus@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  window.location.href = mailtoLink;
});
