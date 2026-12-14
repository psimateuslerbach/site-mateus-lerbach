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

// Medição (Google Analytics): só carrega se a pessoa aceitar os cookies
const gaId = document.body.dataset.ga;

if (gaId) {
  const aviso = document.getElementById("cookies");
  const CHAVE = "cookies-medicao";
  const lerEscolha = () => { try { return localStorage.getItem(CHAVE); } catch { return null; } };
  const guardarEscolha = (valor) => { try { localStorage.setItem(CHAVE, valor); } catch { /* navegação privada */ } };
  let medindo = false;

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }

  const ligarMedicao = () => {
    if (medindo) return;
    medindo = true;
    gtag("consent", "default", {
      analytics_storage: "granted",
      ad_storage: "granted",
      ad_user_data: "granted",
      ad_personalization: "denied", // saúde mental: sem remarketing
    });
    gtag("js", new Date());
    gtag("config", gaId, { allow_google_signals: false, allow_ad_personalization_signals: false });
    const tag = document.createElement("script");
    tag.async = true;
    tag.src = `https://www.googletagmanager.com/gtag/js?id=${gaId}`;
    document.head.append(tag);
  };

  const apagarCookies = () => {
    const dominio = location.hostname.replace(/^www\./, "");
    document.cookie.split("; ").map((c) => c.split("=")[0]).filter((n) => /^_(ga|gcl)/.test(n)).forEach((nome) => {
      ["", `; domain=${dominio}`, `; domain=.${dominio}`].forEach((d) => {
        document.cookie = `${nome}=; max-age=0; path=/${d}`;
      });
    });
  };

  aviso.addEventListener("click", (event) => {
    const escolha = event.target.dataset.cookies;
    if (!escolha) return;
    guardarEscolha(escolha);
    aviso.hidden = true;
    if (escolha === "sim") return ligarMedicao();
    apagarCookies();
    if (medindo) location.reload();
  });

  document.getElementById("cookiesRever").addEventListener("click", () => { aviso.hidden = false; });

  document.addEventListener("click", (event) => {
    if (medindo && event.target.closest('a[href^="https://wa.me/"]')) gtag("event", "clique_whatsapp");
  });

  const escolha = lerEscolha();
  if (escolha === "sim") ligarMedicao();
  else if (!escolha) aviso.hidden = false;
}
