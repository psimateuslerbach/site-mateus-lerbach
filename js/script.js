// Menu mobile
const navToggle = document.getElementById("navToggle");
const navLinks = document.getElementById("navLinks");

navToggle.addEventListener("click", () => {
  const isOpen = navLinks.classList.toggle("is-open");
  navToggle.setAttribute("aria-expanded", isOpen);
});

// Formulário de contato (só na página inicial) -> abre o app de e-mail
const contactForm = document.getElementById("contactForm");

if (contactForm) {
  const formFeedback = document.getElementById("formFeedback");

  const showFeedback = (message, isSuccess) => {
    formFeedback.textContent = message;
    formFeedback.className = `contact__feedback ${isSuccess ? "success" : "error"}`;
    formFeedback.style.display = "block";
  };

  contactForm.addEventListener("submit", (event) => {
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const message = document.getElementById("message").value.trim();

    if (!name) return showFeedback("Por favor, preencha seu nome.", false);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return showFeedback("Por favor, insira um e-mail válido.", false);
    if (!message) return showFeedback("Por favor, digite sua mensagem.", false);

    showFeedback("✓ Mensagem pronta! Seu aplicativo de e-mail será aberto em instantes.", true);

    const subject = `Contato pelo site - ${name}`;
    const body = `${message}\n\n---\nNome: ${name}\nE-mail para retorno: ${email}`;

    setTimeout(() => {
      window.location.href = `mailto:lerbachmateus@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      contactForm.reset();
      setTimeout(() => { formFeedback.style.display = "none"; }, 3000);
    }, 1500);
  });
}
