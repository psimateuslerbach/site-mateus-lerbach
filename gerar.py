#!/usr/bin/env python3
"""Gera as páginas do site a partir do conteúdo abaixo.

Uso:  python3 gerar.py
Depois: conferir, commit e push (o GitHub Pages publica sozinho).

O domínio próprio fica em BASE e no arquivo CNAME (não apagar).
"""
import json
import os
from datetime import date
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).parent

# ---------------------------------------------------------------- dados fixos
BASE = "https://psimateuslerbach.com.br/"
NOME = "Mateus Brandão Lerbach"
CRP = "CRP 01/26219"
EMAIL = "lerbachmateus@gmail.com"
FONE = "+55 61 99295-4498"
INSTAGRAM = "https://www.instagram.com/psimateuslerbach/"
WHATS = "https://wa.me/5561992954498?text=" + quote(
    "Olá, Mateus. Vi seu site e gostaria de conversar sobre atendimento."
)
# No site aparece só "Liberty Mall, Asa Norte" (sem quadra, bloco nem sala).
ENDERECO = {"rua": "Liberty Mall", "bairro": "Asa Norte", "cep": ""}
HOJE = date.today().isoformat()
VERSAO_CSS = "9"
# Código do Google Analytics (G-XXXXXXXXXX). Vazio = sem medição, sem aviso de cookies e sem página de privacidade.
GA_ID = os.environ.get("GA_ID", "G-6FQVSS3L1G")

APRESENTACAO = (
    "Mateus Brandão Lerbach é psicólogo (CRP 01/26219), com abordagem psicanalítica, "
    "professor universitário, mestre em Psicologia pelo UniCEUB e em percurso de formação na Associação Lacaniana "
    "de Brasília. Atende adolescentes e adultos online em todo o Brasil e presencialmente em Brasília (DF)."
)

ICONE_WHATS = (
    '<svg viewBox="0 0 32 32" width="{t}" height="{t}" fill="currentColor" aria-hidden="true"><path d="M16.004 3C9.377 3 4 8.377 4 15.004c0 2.396.696 4.63 1.902 6.51L4.2 27.9l6.53-1.712a11.94 11.94 0 0 0 5.274 1.24h.005C22.63 27.428 28 22.05 28 15.423 28 8.796 22.63 3.42 16.004 3.42V3zm7.02 16.94c-.3.84-1.75 1.6-2.4 1.7-.62.09-1.4.13-2.26-.14-.52-.16-1.19-.38-2.06-.75-3.62-1.56-5.98-5.2-6.16-5.44-.18-.24-1.47-1.96-1.47-3.74 0-1.78.93-2.65 1.26-3.01.33-.36.72-.45.96-.45.24 0 .48 0 .69.01.22.01.52-.08.81.62.3.72 1.03 2.5 1.12 2.68.09.18.15.39.03.63-.12.24-.18.39-.36.6-.18.21-.38.47-.54.63-.18.18-.37.37-.16.73.21.36.93 1.53 2 2.48 1.37 1.22 2.53 1.6 2.89 1.78.36.18.57.15.78-.09.21-.24.9-1.05 1.14-1.41.24-.36.48-.3.81-.18.33.12 2.1.99 2.46 1.17.36.18.6.27.69.42.09.15.09.87-.21 1.71z"/></svg>'
)

MENU = [
    ("", "Início"),
    ("psicanalise-online/", "Online"),
    ("psicologo-brasilia/", "Presencial"),
    ("primeira-sessao/", "Como funciona"),
    ("perguntas-frequentes/", "Perguntas"),
    ("textos/", "Textos"),
    ("sobre/", "Sobre"),
]


def whats_link(classe, texto="Conversar no WhatsApp"):
    return f'<a href="{WHATS}" class="{classe}" target="_blank" rel="noopener">{texto}</a>'


# ---------------------------------------------------------------- schema.org
def schema_base():
    pessoa = {
        "@type": "Person",
        "@id": BASE + "#mateus",
        "name": NOME,
        "alternateName": "Mateus Lerbach",
        "jobTitle": ["Psicólogo", "Professor universitário"],
        "description": APRESENTACAO,
        "url": BASE,
        "image": BASE + "assets/img/mateus-contato.jpg",
        "email": EMAIL,
        "telephone": FONE,
        "knowsLanguage": "pt-BR",
        "knowsAbout": ["Psicanálise", "Psicoterapia", "Gênero", "Masculinidades",
                       "Sexualidade", "Psicologia clínica"],
        "alumniOf": {"@type": "CollegeOrUniversity",
                     "name": "Centro Universitário de Brasília (UniCEUB)"},
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential",
             "credentialCategory": "Registro profissional", "name": CRP,
             "recognizedBy": {"@type": "Organization",
                              "name": "Conselho Regional de Psicologia da 1ª Região (DF)"}},
            {"@type": "EducationalOccupationalCredential",
             "credentialCategory": "degree", "name": "Mestrado em Psicologia",
             "recognizedBy": {"@type": "CollegeOrUniversity", "name": "UniCEUB"}},
        ],
        "sameAs": [INSTAGRAM],
    }
    endereco = {"@type": "PostalAddress", "addressLocality": "Brasília",
                "addressRegion": "DF", "addressCountry": "BR"}
    if ENDERECO:
        endereco.update(streetAddress=ENDERECO["rua"])
        if ENDERECO["cep"]:
            endereco["postalCode"] = ENDERECO["cep"]
    consultorio = {
        "@type": ["MedicalBusiness", "ProfessionalService"],
        "@id": BASE + "#consultorio",
        "name": "Mateus Lerbach | Psicólogo",
        "description": APRESENTACAO,
        "url": BASE,
        "image": BASE + "assets/img/mateus-contato.jpg",
        "logo": BASE + "assets/img/logo-azul.png",
        "email": EMAIL,
        "telephone": FONE,
        "address": endereco,
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "09:00", "closes": "19:00"},
        "areaServed": [{"@type": "Country", "name": "Brasil"},
                       {"@type": "City", "name": "Brasília"}],
        "founder": {"@id": BASE + "#mateus"},
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {
                "@type": "Service", "name": "Psicoterapia psicanalítica online",
                "areaServed": {"@type": "Country", "name": "Brasil"},
                "url": BASE + "psicanalise-online/"}},
            {"@type": "Offer", "itemOffered": {
                "@type": "Service", "name": "Psicoterapia psicanalítica presencial em Brasília",
                "areaServed": {"@type": "City", "name": "Brasília"},
                "url": BASE + "psicologo-brasilia/"}},
        ],
        "sameAs": [INSTAGRAM],
    }
    site = {"@type": "WebSite", "@id": BASE + "#site", "name": "Mateus Lerbach | Psicólogo",
            "url": BASE, "inLanguage": "pt-BR", "publisher": {"@id": BASE + "#consultorio"}}
    return [pessoa, consultorio, site]


def schema_faq(perguntas):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": p,
         "acceptedAnswer": {"@type": "Answer", "text": texto_puro(r)}}
        for p, r in perguntas]}


def texto_puro(html):
    import re
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


# ---------------------------------------------------------------- layout
def pagina(caminho, titulo, descricao, corpo, schema_extra=(), cta=True, data_mod=HOJE):
    nivel = caminho.count("/")
    r = "../" * nivel  # prefixo relativo até a raiz
    url = BASE + caminho
    grafo = schema_base() + [{
        "@type": "WebPage", "@id": url, "url": url, "name": titulo,
        "description": descricao, "inLanguage": "pt-BR", "dateModified": data_mod,
        "isPartOf": {"@id": BASE + "#site"}, "about": {"@id": BASE + "#mateus"}}] + list(schema_extra)
    ld = json.dumps({"@context": "https://schema.org", "@graph": grafo},
                    ensure_ascii=False, indent=1)

    menu = "\n".join(
        f'      <li><a href="{(r + href) or "./"}"{" aria-current=page" if href == caminho else ""}>{nome}</a></li>'
        for href, nome in MENU)
    rodape_links = "\n".join(
        f'        <li><a href="{(r + href) or "./"}">{nome}</a></li>' for href, nome in [
            ("", "Início"),
            ("psicanalise-online/", "Psicanálise online"),
            ("psicologo-brasilia/", "Presencial em Brasília"),
            ("terapia-para-homens/", "Homens e masculinidade"),
            ("primeira-sessao/", "Como funciona"),
            ("perguntas-frequentes/", "Perguntas frequentes"),
            ("textos/", "Textos"),
            ("sobre/", "Formação e trajetória"),
        ])
    faixa = f"""
  <section class="cta-band">
    <div class="container cta-band__inner">
      <div>
        <h2>Quer conversar sobre começar?</h2>
        <p>Escreva pelo WhatsApp. Não é preciso explicar o motivo por mensagem: isso fica para a primeira sessão.</p>
      </div>
      {whats_link("btn btn--primary", "Conversar no WhatsApp")}
    </div>
  </section>""" if cta else ""

    privacidade = f"""
  <p class="site-footer__copy"><a href="{r}privacidade/">Privacidade</a> · <button type="button" class="link-button" id="cookiesRever">Rever cookies</button></p>""" if GA_ID else ""
    aviso = f"""
<div class="cookies" id="cookies" role="region" aria-label="Aviso de cookies" hidden>
  <p>Posso usar cookies para medir as visitas ao site? <a href="{r}privacidade/">Saiba mais</a></p>
  <div class="cookies__acoes">
    <button type="button" class="btn btn--cookies" data-cookies="nao">Recusar</button>
    <button type="button" class="btn btn--cookies" data-cookies="sim">Aceitar</button>
  </div>
</div>
""" if GA_ID else ""

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{titulo}</title>
<meta name="description" content="{descricao}">
<meta name="author" content="{NOME}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}">
<meta property="og:image" content="{BASE}assets/img/mateus-contato.jpg">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{r}assets/img/logo-azul.png">
<link rel="stylesheet" href="{r}css/style.css?v={VERSAO_CSS}">
<script type="application/ld+json">
{ld}
</script>
</head>
<body{f' data-ga="{GA_ID}"' if GA_ID else ""}>

<header class="site-header">
  <nav class="nav container" aria-label="Principal">
    <a href="{r or './'}" class="nav__brand">
      <img src="{r}assets/img/logo-azul.png" alt="Mateus Lerbach, Psicólogo" class="nav__logo" width="44" height="44">
    </a>
    <button class="nav__toggle" id="navToggle" aria-label="Abrir menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
    <ul class="nav__links" id="navLinks">
{menu}
      <li>{whats_link("nav__cta", "Agendar")}</li>
    </ul>
  </nav>
</header>

<main>
{corpo}
{faixa}
</main>

<footer class="site-footer">
  <div class="container site-footer__grid">
    <div>
      <img src="{r}assets/img/logo-branco.png" alt="" class="site-footer__logo">
      <p><strong>{NOME}</strong><br>Psicólogo · {CRP}</p>
      <p>Psicanálise online para todo o Brasil<br>Presencial em Brasília (DF)</p>
    </div>
    <nav aria-label="Páginas">
      <ul class="site-footer__links">
{rodape_links}
      </ul>
    </nav>
    <div>
      <p>{whats_link("", "WhatsApp")}<br>
      <a href="mailto:{EMAIL}">{EMAIL}</a><br>
      <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @psimateuslerbach</a></p>
      <p class="site-footer__small">Em situação de crise ou risco, procure o CVV (ligue 188, 24h) ou o SAMU (192).</p>
    </div>
  </div>
  <p class="site-footer__copy">&copy; <span id="year">{date.today().year}</span> Mateus Lerbach · Psicólogo · {CRP}</p>{privacidade}
</footer>

<a href="{WHATS}" class="whatsapp-float" target="_blank" rel="noopener" aria-label="Conversar no WhatsApp">
  {ICONE_WHATS.format(t=28)}
</a>
{aviso}
<script src="{r}js/script.js?v={VERSAO_CSS}"></script>
</body>
</html>
"""
    destino = RAIZ / caminho / "index.html" if caminho else RAIZ / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")
    return caminho, data_mod


def topo(sobre, titulo, lead):
    return f"""
  <section class="page-hero">
    <div class="container">
      <span class="eyebrow eyebrow--light">{sobre}</span>
      <h1>{titulo}</h1>
      <p class="page-hero__lead">{lead}</p>
    </div>
  </section>"""


# ---------------------------------------------------------------- conteúdo
PAGINAS = []

# ---- Início
PAGINAS.append(pagina(
    "",
    "Mateus Lerbach | Psicólogo · Psicanálise online e em Brasília",
    "Mateus Lerbach, psicólogo (CRP 01/26219) de abordagem psicanalítica. Atendimento para adolescentes e adultos "
    "online em todo o Brasil e presencial em Brasília (DF). Mestre em Psicologia, com pesquisa em gênero e masculinidades.",
    f"""
  <section id="inicio" class="hero">
    <span class="deco-ring deco-ring--1" aria-hidden="true"></span>
    <span class="deco-ring deco-ring--2" aria-hidden="true"></span>
    <div class="container hero__inner">
      <div class="hero__text">
        <img src="assets/img/logo-branco.png" alt="" class="hero__logo">
        <h1>Um espaço de escuta, compreensão e cuidado.</h1>
        <p class="hero__subtitle">
          Atendimento psicológico com abordagem psicanalítica para adolescentes e adultos que buscam
          compreender suas histórias, vínculos e repetições, num percurso que respeita
          o tempo de cada um. Online para todo o Brasil e presencial em Brasília (DF).
        </p>
        <p class="hero__note">Atendo pessoas de todos os gêneros, a partir de 14 anos.</p>
        <div class="hero__actions">
          {whats_link("btn btn--primary", "Agendar pelo WhatsApp")}
          <a href="primeira-sessao/" class="btn btn--ghost">Como funciona</a>
        </div>
      </div>
      <div class="hero__figure">
        <span class="hero__blob" aria-hidden="true"></span>
        <img src="assets/img/mateus-contato.jpg" alt="Mateus Lerbach, psicólogo" class="hero__photo" width="700" height="933">
      </div>
    </div>
  </section>

  <section id="sobre" class="section">
    <span class="deco-ring deco-ring--3" aria-hidden="true"></span>
    <div class="container section__grid">
      <div class="section__text">
        <span class="eyebrow">Sobre mim</span>
        <h2>Mateus Lerbach</h2>
        <p>
          Sou psicólogo clínico (CRP 01/26219), professor universitário e mestre em Psicologia, com dissertação
          intitulada <em>“Gênero, Saúde e Subjetividade: a psicoterapia e a possibilidade
          de produção de novos recursos subjetivos”</em>. Hoje me dedico ao
          aprofundamento em psicanálise, buscando constituir, em cada atendimento,
          um espaço de escuta cuidadosa e atenta às histórias que me são confiadas.
        </p>
        <p>
          Gênero e masculinidade são meu campo de pesquisa acadêmica, que investiga
          como essas questões atravessam a experiência subjetiva masculina. Esse campo
          não restringe minha clínica, aberta a adolescentes e adultos de todos os gêneros.
        </p>
        <p>
          Compreendo o processo terapêutico, antes de tudo, como um encontro: um
          espaço de alteridade no qual duas pessoas constroem, juntas, novos
          sentidos para aquilo que é vivido. Mais do que oferecer respostas prontas,
          meu trabalho consiste em sustentar um espaço de fala no qual cada história
          possa ser ouvida com profundidade, sem pressa e sem julgamento.
        </p>
        <p>
          Atendo presencialmente em consultório, em Brasília (DF), e online,
          por videochamada, pacientes de todo o Brasil.
        </p>
        <p><a href="sobre/">Formação e trajetória completas →</a></p>
        <blockquote class="pull-quote">
          <p>“A psicoterapia não ocorre de forma linear: ela se dá por nuances, idas e
          vindas, momentos cíclicos em que o indivíduo retorna, não ao mesmo lugar,
          mas a um novo momento do seu desenvolvimento, em que aquilo que era posto
          anteriormente, ao ser elaborado, é superado para a produção de algo novo.”</p>
          <cite>Mateus Brandão Lerbach, na conclusão de sua dissertação de mestrado,
          <em>“Gênero, Saúde e Subjetividade”</em> (UniCEUB, 2026)</cite>
        </blockquote>
      </div>
      <div class="section__figure">
        <div class="photo-frame">
          <img src="assets/img/mateus-camisa-branca.jpg" alt="Mateus Lerbach em seu consultório" class="section__photo" width="700" height="933" loading="lazy">
        </div>
      </div>
    </div>
  </section>

  <section id="abordagem" class="section section--tinted">
    <span class="deco-ring deco-ring--4" aria-hidden="true"></span>
    <div class="container">
      <span class="eyebrow">Abordagem</span>
      <h2>Como se estrutura o atendimento</h2>
      <p class="section__lead">
        Cada processo é singular, mas todos partem de um mesmo princípio:
        um espaço semanal, protegido e sem pressa, no qual a fala pode circular
        livremente. A partir da psicanálise, o trabalho consiste em construir,
        aos poucos, sentido para aquilo que muitas vezes chega de forma
        confusa ou silenciada.
      </p>
      <div class="cards">
        <a class="card card--link" href="primeira-sessao/">
          <span class="card__icon" aria-hidden="true"><span class="dot"></span></span>
          <h3>Psicoterapia individual</h3>
          <p>Atendimento a adolescentes e adultos em sessões semanais de até 50 minutos, num processo contínuo de escuta e elaboração.</p>
          <span class="card__more">Como funciona →</span>
        </a>
        <a class="card card--link" href="psicanalise-online/">
          <span class="card__icon" aria-hidden="true"><span class="dot"></span></span>
          <h3>Psicanálise online</h3>
          <p>Por videochamada, para quem está em qualquer cidade do Brasil, com o mesmo enquadre e o mesmo sigilo do consultório.</p>
          <span class="card__more">Atendimento online →</span>
        </a>
        <a class="card card--link" href="psicologo-brasilia/">
          <span class="card__icon" aria-hidden="true"><span class="dot"></span></span>
          <h3>Presencial em Brasília</h3>
          <p>Atendimento em consultório, em Brasília (DF), para quem prefere o encontro na mesma sala.</p>
          <span class="card__more">Atendimento presencial →</span>
        </a>
        <a class="card card--link" href="terapia-para-homens/">
          <span class="card__icon" aria-hidden="true"><span class="dot"></span></span>
          <h3>Gênero e masculinidades</h3>
          <p>Campo de pesquisa e de atuação clínica, voltado à forma como essas questões atravessam a experiência de cada um.</p>
          <span class="card__more">Saiba mais →</span>
        </a>
      </div>
    </div>
  </section>

  <section id="pesquisa" class="section">
    <div class="container section__grid section__grid--reverse">
      <div class="section__text">
        <span class="eyebrow">Pesquisa e formação</span>
        <h2>Uma prática dialogada com a pesquisa</h2>
        <p>
          Sou mestre em Psicologia, com a dissertação <em>“Gênero, Saúde e Subjetividade:
          a psicoterapia e a possibilidade de produção de novos recursos subjetivos”</em>,
          que investiga o atendimento clínico com homens adultos. A pesquisa caminha
          lado a lado com a clínica: um interesse contínuo em como sexualidade, gênero
          e masculinidade atravessam a experiência, e em como a psicoterapia pode ser
          um espaço de produção de novos recursos diante dessas questões.
        </p>
        <p>
          Essa dupla formação, clínica e acadêmica, orienta minha escuta: atenta não
          apenas ao que é dito, mas também à forma como o contexto, a cultura e as
          relações de cada paciente compõem sua experiência.
        </p>
      </div>
      <div class="section__figure">
        <div class="research-card">
          <span class="research-card__label">Dissertação de mestrado</span>
          <p class="research-card__title">“Gênero, Saúde e Subjetividade: a psicoterapia
          e a possibilidade de produção de novos recursos subjetivos”</p>
          <span class="research-card__divider"></span>
          <p class="research-card__meta">Mestrado em Psicologia · UniCEUB</p>
        </div>
      </div>
    </div>
    <div class="container">
      <blockquote class="hegel-quote">
        <p>
          “O botão desaparece no desabrochar da flor, e poderia dizer-se que a flor
          o refuta; do mesmo modo, o fruto faz da flor um falso ser-aí da planta.
          Essas formas não apenas se distinguem: repelem-se como incompatíveis entre
          si. Mas sua natureza fluida faz delas momentos de uma mesma unidade orgânica,
          na qual todos são igualmente necessários, e é essa necessidade que
          constitui a vida do todo.”
        </p>
        <cite>G. W. F. Hegel, <em>Fenomenologia do Espírito</em> · epígrafe da dissertação</cite>
      </blockquote>
    </div>
  </section>

  <section id="contato" class="section section--dark">
    <div class="container contact">
      <span class="eyebrow eyebrow--light">Contato</span>
      <h2>Agende sua primeira sessão</h2>
      <p class="contact__intro">
        O caminho mais rápido é o WhatsApp. Se preferir, escreva por e-mail:
        o retorno é dado o mais breve possível.
      </p>
      <p>{whats_link("btn btn--primary", "Conversar no WhatsApp")}</p>

      <div class="contact__grid">
        <form class="contact__form" id="contactForm">
          <label for="name">Nome</label>
          <input type="text" id="name" name="name" required>

          <label for="email">E-mail</label>
          <input type="email" id="email" name="email" required>

          <label for="message">Mensagem</label>
          <textarea id="message" name="message" rows="4" required></textarea>

          <button type="submit" class="btn btn--primary">Enviar mensagem</button>
          <p class="contact__form-note">Este formulário abre seu aplicativo de e-mail com a mensagem preenchida.</p>
          <div id="formFeedback" class="contact__feedback" style="display: none;"></div>
        </form>

        <div class="contact__details">
          <p><strong>E-mail</strong><a href="mailto:{EMAIL}">{EMAIL}</a></p>
          <p><strong>WhatsApp</strong>{whats_link("", "Conversar no WhatsApp")}</p>
          <p><strong>Atendimento</strong>Online para todo o Brasil · presencial em Brasília (DF)</p>
          <p><strong>Registro</strong>{CRP}</p>
        </div>
      </div>
    </div>
  </section>""",
    cta=False,
))

# ---- Psicanálise online
PAGINAS.append(pagina(
    "psicanalise-online/",
    "Psicanálise online para todo o Brasil | Mateus Lerbach, Psicólogo",
    "Atendimento psicanalítico online para adolescentes e adultos em qualquer cidade do Brasil, por videochamada, "
    "em sessões semanais. Mateus Lerbach, psicólogo, CRP 01/26219.",
    topo("Atendimento online", "Psicanálise online, de qualquer lugar do Brasil",
         "Atendo adolescentes e adultos por videochamada, em sessões semanais de até 50 minutos. "
         "O trabalho é o mesmo do consultório: um espaço regular de fala, com sigilo e sem pressa.") + """
  <section class="section">
    <div class="container prose">
      <h2>Como funciona</h2>
      <p>Atendo de segunda a sexta, das 9h às 19h, com hora marcada.</p>
      <p>Combinamos pelo WhatsApp um horário fixo na semana, que passa a ser seu. No horário, a sessão
      acontece por videochamada, numa plataforma que combinamos na primeira sessão.
      Os horários são sempre no horário de Brasília, o que ajusto com você se estiver
      em outro fuso.</p>
      <p>Para que a sessão funcione bem, vale ter:</p>
      <ul>
        <li>um lugar reservado, onde você possa falar sem ser ouvido por outras pessoas;</li>
        <li>fone de ouvido e uma conexão de internet estável;</li>
        <li>o hábito de tratar aquele horário como um compromisso, do mesmo jeito que seria no consultório.</li>
      </ul>
      <p>As sessões não são gravadas.</p>

      <h2>A análise online funciona?</h2>
      <p>A psicanálise se apoia na palavra e na regularidade dos encontros, não nas
      paredes da sala. O que sustenta o trabalho é haver um tempo e um lugar que se
      repetem, alguém que escuta com atenção e alguém que pode falar livremente.
      Isso se mantém pela tela.</p>
      <p>O atendimento psicológico online é regulamentado pelo Conselho Federal de
      Psicologia e segue as mesmas regras de ética e sigilo do presencial.</p>

      <h2>Para quem o online costuma fazer sentido</h2>
      <p>Para quem mora numa cidade onde é difícil encontrar um psicanalista, para quem
      viaja com frequência ou mudou de cidade, para quem tem uma rotina em que o
      deslocamento até um consultório inviabilizaria o horário semanal. E para quem,
      simplesmente, se sente mais à vontade falando de casa.</p>
      <p>Há situações em que o presencial ou outro tipo de serviço é mais indicado,
      como momentos de crise aguda. Se for esse o caso, conversamos sobre isso logo
      no início. Em risco imediato, procure o CVV (188) ou o SAMU (192).</p>

      <h2>Sigilo</h2>
      <p>Tudo o que é dito na sessão é protegido pelo sigilo profissional, previsto no
      Código de Ética do psicólogo. Registros são guardados com segurança e nada é
      compartilhado sem a sua autorização, salvo nas exceções que a própria lei prevê.</p>

      <p class="prose__links">Veja também: <a href="../primeira-sessao/">como funciona a primeira sessão</a>
      · <a href="../perguntas-frequentes/">perguntas frequentes</a>
      · <a href="../psicologo-brasilia/">atendimento presencial em Brasília</a></p>
    </div>
  </section>""",
))

# ---- Presencial Brasília
if ENDERECO:
    cep = f", CEP {ENDERECO['cep']}" if ENDERECO["cep"] else ""
    onde = (f"<p>O consultório fica no <strong>{ENDERECO['rua']}, {ENDERECO['bairro']}, "
            f"Brasília (DF){cep}</strong>. O número da sala é enviado quando combinamos a primeira sessão.</p>")
else:
    onde = "<p>O consultório fica em Brasília (DF). O endereço completo é enviado quando combinamos a primeira sessão.</p>"
PAGINAS.append(pagina(
    "psicologo-brasilia/",
    "Psicólogo em Brasília (DF), abordagem psicanalítica | Mateus Lerbach",
    "Atendimento psicológico presencial em Brasília (DF), com abordagem psicanalítica, para adolescentes e adultos. "
    "Sessões semanais em consultório. Mateus Lerbach, psicólogo, CRP 01/26219.",
    topo("Atendimento presencial", "Psicólogo em Brasília, com abordagem psicanalítica",
         "Para quem prefere o encontro na mesma sala. Sessões semanais de até 50 minutos, "
         "com abordagem psicanalítica, para adolescentes e adultos. Atendimento particular, "
         "com recibo para pedir reembolso ao plano de saúde, se o seu contrato permitir.") + f"""
  <section class="section">
    <div class="container prose">
      <h2>Onde</h2>
      {onde}

      <h2>Como é o atendimento</h2>
      <p>Atendo de segunda a sexta, das 9h às 19h, com hora marcada.</p>
      <p>Combinamos um horário fixo por semana. Cada sessão dura até 50 minutos. Não
      há roteiro nem tarefas: você fala do que quiser, do jeito que puder, e o trabalho
      vai se construindo a partir disso.</p>
      <p>Algumas pessoas chegam com uma questão clara; outras chegam com um incômodo
      difícil de nomear, ou porque percebem que certas coisas se repetem na vida
      delas. Qualquer um desses começos serve.</p>

      <h2>Presencial ou online</h2>
      <p>O presencial costuma ser a escolha de quem gosta de sair de casa para a sessão,
      de ter um lugar separado da rotina. Se a sua rotina mudar ao longo do processo,
      conversamos sobre a possibilidade de seguir pelo <a href="../psicanalise-online/">atendimento online</a>.</p>

      <h2>Formação</h2>
      <p>Sou psicólogo (CRP 01/26219) e mestre em Psicologia pelo UniCEUB, com percurso de
      formação em psicanálise na Associação Lacaniana de Brasília. Também sou
      professor universitário.
      <a href="../sobre/">Trajetória completa</a>.</p>

      <p class="prose__links">Veja também: <a href="../primeira-sessao/">como funciona a primeira sessão</a>
      · <a href="../perguntas-frequentes/">perguntas frequentes</a></p>
    </div>
  </section>""",
))

# ---- Homens e masculinidade
PAGINAS.append(pagina(
    "terapia-para-homens/",
    "Psicoterapia, homens e masculinidades | Mateus Lerbach, Psicólogo",
    "Psicoterapia psicanalítica para homens: dificuldade de falar do que sente, sexualidade, vícios, "
    "pornografia, relacionamentos. Online para todo o Brasil e presencial em Brasília. Mateus Lerbach, CRP 01/26219.",
    topo("Gênero e masculinidades", "Homens, masculinidade e vida emocional",
         "Minha pesquisa de mestrado foi sobre psicoterapia com homens adultos. "
         "É um campo de estudo que orienta minha escuta, não um critério de quem eu atendo.") + """
  <section class="section">
    <div class="container prose">
      <h2>Por que esse tema</h2>
      <p>Muitos homens aprenderam cedo que certas coisas não se dizem. Que tristeza vira
      cansaço, que medo vira irritação, que pedir ajuda é sinal de fraqueza. Não por
      escolha, mas porque foi assim que aprenderam a existir. Esse aprendizado tem um
      custo, e ele costuma aparecer nos vínculos, no corpo, no trabalho, na forma de
      lidar com perdas.</p>
      <p>Na minha dissertação, <em>“Gênero, Saúde e Subjetividade: a psicoterapia e a
      possibilidade de produção de novos recursos subjetivos”</em>, acompanhei processos
      terapêuticos com homens adultos para entender como a clínica pode abrir espaço para
      outros modos de sentir e de se relacionar.</p>

      <h2>Temas que costumam aparecer</h2>
      <ul>
        <li>dificuldade de falar sobre o que sente, ou mesmo de saber o que sente;</li>
        <li>relacionamentos que terminam sempre do mesmo jeito;</li>
        <li>pressão por desempenho, no trabalho, na sexualidade, no papel de provedor;</li>
        <li>raiva que aparece desproporcional, ou que parece não ter de onde vir;</li>
        <li>paternidade, e a relação com o próprio pai;</li>
        <li>o medo de assumir quem se é e de ser julgado por isso;</li>
        <li>conflitos em relação à própria sexualidade;</li>
        <li>vícios, quando algo que começou como escape passa a ocupar espaço demais na vida;</li>
        <li>consumo de pornografia que deixou de ser escolha e virou fonte de culpa ou de afastamento;</li>
        <li>sensação de vazio quando tudo, por fora, parece estar em ordem.</li>
      </ul>
      <p>Não é preciso chegar com nenhum desses nomes. É comum o primeiro passo ser só a
      percepção de que algo não vai bem.</p>

      <h2>Uma clínica aberta</h2>
      <p>Atendo adolescentes e adultos de todos os gêneros. O tema da masculinidade interessa também a
      quem convive com homens, a quem se questiona sobre o próprio lugar de gênero, e a
      quem simplesmente procura um espaço de escuta. A pesquisa informa a clínica; não a
      restringe.</p>

      <p class="prose__links">Veja também: <a href="../textos/homens-e-terapia/">homens, terapia e o que a gente aprendeu a não dizer</a>
      · <a href="../psicanalise-online/">atendimento online</a>
      · <a href="../primeira-sessao/">como funciona a primeira sessão</a></p>
    </div>
  </section>""",
))

# ---- Como funciona
PAGINAS.append(pagina(
    "primeira-sessao/",
    "Como funciona a primeira sessão | Mateus Lerbach, Psicólogo",
    "Do primeiro contato pelo WhatsApp ao horário semanal: como começa o atendimento psicanalítico "
    "com Mateus Lerbach, psicólogo (CRP 01/26219), online ou em Brasília.",
    topo("Como funciona", "Como começa o atendimento",
         "Começar pode parecer mais difícil do que é. Aqui está o caminho, passo a passo, "
         "para que você saiba o que esperar.") + """
  <section class="section">
    <div class="container prose">
      <ol class="steps">
        <li>
          <h2>Você manda uma mensagem</h2>
          <p>Pelo WhatsApp ou por e-mail. Basta dizer que gostaria de conversar sobre
          atendimento. Não é preciso explicar o motivo por escrito: isso fica para a sessão.</p>
        </li>
        <li>
          <h2>Combinamos horário e modalidade</h2>
          <p>Respondo com os horários disponíveis, a modalidade (online ou presencial em
          Brasília), o valor e a forma de pagamento. Você escolhe com calma.</p>
        </li>
        <li>
          <h2>A primeira sessão</h2>
          <p>É uma sessão como as outras, e é cobrada normalmente. É o momento de você falar do que te trouxe, do jeito que conseguir, e para
          tirar as dúvidas que tiver sobre o atendimento. Também serve para você perceber se
          se sente à vontade para seguir. Ninguém precisa decidir nada antes de chegar.</p>
        </li>
        <li>
          <h2>O horário passa a ser seu</h2>
          <p>Se decidirmos seguir, o atendimento acontece uma vez por semana, no mesmo dia e
          horário, em sessões de até 50 minutos. A duração do processo não é fixada de
          antemão: ela depende do que vai se construindo ao longo do caminho.</p>
        </li>
      </ol>

      <h2>Se for para um adolescente</h2>
      <p>Atendo adolescentes a partir de 14 anos. Para menores de 18 anos, o primeiro contato costuma ser feito por um responsável, que
      autoriza o atendimento. Fazemos uma conversa inicial com os responsáveis e, depois, as
      sessões são com o adolescente, com o sigilo dele preservado. Mais detalhes nas
      <a href="../perguntas-frequentes/">perguntas frequentes</a>.</p>

      <h2>Valores e pagamento</h2>
      <p>O atendimento é particular, sem convênio com planos de saúde. Todas as sessões são
      cobradas, inclusive a primeira. O valor e as condições de pagamento são informados no
      primeiro contato. Emito recibo para cada
      pagamento, válido para dedução no Imposto de Renda.</p>
      <p>Muitos planos de saúde reembolsam sessões de psicoterapia feitas fora da rede, e o
      recibo serve para esse pedido. O reembolso é solicitado por você, diretamente ao seu plano,
      e é de sua responsabilidade: valores, prazos e exigências dependem do contrato de cada um.
      Vale consultar o seu plano antes de começar.</p>

      <h2>Sigilo</h2>
      <p>O que é dito em sessão fica entre nós, conforme o Código de Ética Profissional
      do Psicólogo.</p>

      <p class="prose__links">Veja também: <a href="../perguntas-frequentes/">perguntas frequentes</a>
      · <a href="../psicanalise-online/">atendimento online</a>
      · <a href="../psicologo-brasilia/">atendimento presencial em Brasília</a></p>
    </div>
  </section>""",
))

# ---- Perguntas frequentes
FAQ = [
    ("Qual a diferença entre psicólogo e psicanalista?",
     "Psicólogo é quem se formou em Psicologia e tem registro no Conselho Regional de Psicologia (CRP). "
     "Psicanalista é quem trabalha a partir da psicanálise, o que exige uma formação própria, feita em "
     "instituições psicanalíticas. Eu sou psicólogo (CRP 01/26219) e trabalho com a psicanálise como "
     "abordagem clínica, com percurso de formação na Associação Lacaniana de Brasília."),
    ("O que é psicanálise, em poucas palavras?",
     "É uma forma de tratamento pela fala. Em vez de seguir um roteiro, você fala livremente, e a escuta "
     "do analista ajuda a perceber o que se repete, o que fica de fora e o que se diz sem querer. O "
     "objetivo não é dar conselhos, mas abrir espaço para que você se relacione de outro modo com a "
     "própria história."),
    ("Terapia online funciona?",
     "Sim. A psicanálise depende da palavra e da regularidade dos encontros, e as duas coisas se mantêm "
     "por videochamada. O atendimento online é regulamentado pelo Conselho Federal de Psicologia e segue "
     "as mesmas regras de ética e sigilo do presencial. O que ele pede é um lugar reservado e uma "
     "conexão estável."),
    ("Você atende online em qualquer cidade?",
     "Sim, atendo adolescentes e adultos de qualquer lugar do Brasil, sempre no horário de Brasília. Presencialmente, "
     "atendo em Brasília (DF)."),
    ("Quanto dura cada sessão e com que frequência?",
     "As sessões duram até 50 minutos e acontecem uma vez por semana, no mesmo dia e horário."),
    ("Quanto tempo dura o tratamento?",
     "Não há um número de sessões definido de antemão. A duração depende do que vai se construindo no "
     "processo, e pode ser conversada a qualquer momento."),
    ("Você atende por plano de saúde?",
     "Não atendo por convênio: o atendimento é particular. Muitos planos de saúde, porém, reembolsam sessões "
     "de psicoterapia feitas com profissionais fora da rede. Para isso, emito recibo de cada pagamento, que "
     "também vale para dedução no Imposto de Renda. O pedido de reembolso é feito por você, diretamente ao "
     "seu plano, e é de sua responsabilidade: valores, prazos e documentos exigidos dependem do contrato de "
     "cada plano. Vale consultar o seu antes de começar."),
    ("A primeira sessão é paga?",
     "Sim. A primeira sessão é cobrada normalmente, como as demais. O valor é informado no primeiro "
     "contato, antes de marcar."),
    ("Quem você atende?",
     "Adolescentes a partir de 14 anos e adultos, de todos os gêneros. Minha pesquisa é sobre psicoterapia com homens e "
     "masculinidades, mas isso não restringe quem eu atendo."),
    ("Como funciona o atendimento de adolescentes?",
     "Atendo adolescentes a partir de 14 anos. Para menores de 18 anos, o atendimento começa com a autorização de pelo menos um responsável, como "
     "prevê o Código de Ética do psicólogo. Costumo fazer uma conversa inicial com os responsáveis e, a partir "
     "daí, as sessões são com o adolescente. O que ele diz em sessão é protegido pelo sigilo: aos responsáveis "
     "é comunicado apenas o estritamente necessário para o cuidado dele, e ele sabe disso desde o começo."),
    ("Preciso saber exatamente o que vou falar?",
     "Não. Muitas pessoas chegam sem saber nomear o que sentem, só com a sensação de que algo não vai bem. "
     "Isso é um bom ponto de partida."),
    ("O que eu falar fica em sigilo?",
     "Sim. O sigilo é um dever ético do psicólogo, previsto no Código de Ética Profissional. As sessões "
     "online não são gravadas e nada é compartilhado sem a sua autorização, salvo nas exceções previstas em lei."),
    ("Como faço para agendar?",
     "Mande uma mensagem pelo WhatsApp (61) 99295-4498 ou pelo e-mail lerbachmateus@gmail.com. "
     "Respondo com horários disponíveis, valor e como funciona a primeira sessão."),
    ("E se eu estiver em crise agora?",
     "Psicoterapia não é um serviço de urgência. Em situação de risco, ligue para o CVV (188, gratuito, 24 horas) "
     "ou para o SAMU (192), ou procure a UPA ou o pronto-socorro mais próximo."),
]
PAGINAS.append(pagina(
    "perguntas-frequentes/",
    "Perguntas frequentes sobre psicanálise e terapia online | Mateus Lerbach",
    "Diferença entre psicólogo e psicanalista, se terapia online funciona, duração das sessões, "
    "plano de saúde, sigilo e como agendar. Respostas de Mateus Lerbach, psicólogo (CRP 01/26219).",
    topo("Perguntas frequentes", "Perguntas frequentes",
         "Respostas curtas para as dúvidas que mais aparecem antes de começar.") + """
  <section class="section">
    <div class="container prose">
""" + "\n".join(f"""      <details class="faq">
        <summary><h2>{p}</h2></summary>
        <p>{r}</p>
      </details>""" for p, r in FAQ) + """
    </div>
  </section>""",
    schema_extra=[schema_faq(FAQ)],
))

# ---- Sobre
PAGINAS.append(pagina(
    "sobre/",
    "Formação e trajetória | Mateus Lerbach, Psicólogo",
    "Mateus Brandão Lerbach, psicólogo (CRP 01/26219), professor universitário, mestre em Psicologia pelo UniCEUB, com percurso "
    "de formação em psicanálise na Associação Lacaniana de Brasília. Clínica, docência e pesquisa.",
    topo("Sobre", "Mateus Brandão Lerbach", APRESENTACAO) + """
  <section class="section">
    <div class="container section__grid">
      <div class="section__text prose prose--inline">
        <h2>Clínica</h2>
        <p>Atuo como psicólogo clínico em consultório particular desde 2023, com abordagem
        psicanalítica. Passei também pelas clínicas AME (2023) e Santé (2023–2024). Atendo
        adolescentes e adultos, online e presencialmente.</p>

        <h2>Formação</h2>
        <ul>
          <li>Graduação em Psicologia, UniCEUB (2022)</li>
          <li>Mestrado em Psicologia Clínica, Saúde e Avaliação Psicológica, UniCEUB (2026).
          Dissertação: <em>“Gênero, Saúde e Subjetividade: a psicoterapia e a possibilidade
          de produção de novos recursos subjetivos”</em></li>
          <li>Percurso de formação em psicanálise na Associação Lacaniana de Brasília (ALB)</li>
          <li>Formação em Metodologia Construtivo-Interpretativa, Instituto Fernando González Rey</li>
        </ul>

        <h2>Docência</h2>
        <p>Além da clínica, sou professor universitário. Vejo a sala de aula como um lugar
        próximo do consultório: nos dois, o trabalho depende de sustentar perguntas em vez de
        entregar respostas prontas, e de levar a sério aquilo que o outro traz.</p>
        <p>Ensinar me obriga a voltar aos conceitos com frequência, a explicá-los de novo a cada
        turma e a ser interrogado por quem os encontra pela primeira vez. Esse exercício mantém
        a teoria viva e em movimento, e isso se reflete na escuta e no cuidado com que conduzo
        cada atendimento.</p>
        <p>A docência também me mantém em diálogo contínuo com a pesquisa e com as discussões
        atuais da psicologia, o que faz da clínica um trabalho sempre em formação.</p>
        <figure class="prose__figure">
          <img src="../assets/img/mateus-mesa-debate.jpg" alt="Mateus Lerbach, de camiseta preta, com outros quatro participantes em uma mesa de debate no auditório do UniCEUB" width="1190" height="669" loading="lazy">
          <figcaption>Em mesa de debate no UniCEUB.</figcaption>
        </figure>

        <h2>Pesquisa</h2>
        <p>Pesquiso psicoterapia, gênero e masculinidades. Apresentei e publiquei trabalhos
        no Simpósio Ibero-Americano de Epistemologia Qualitativa e Teoria da Subjetividade
        (2021, 2023 e 2025) e integrei a organização da edição de 2025.</p>
      </div>
      <div class="section__figure">
        <div class="photo-frame">
          <img src="../assets/img/mateus-camisa-branca.jpg" alt="Mateus Lerbach em seu consultório" class="section__photo" width="700" height="933" loading="lazy">
        </div>
      </div>
    </div>
  </section>""",
))

# ---- Textos
TEXTOS = [{
    "slug": "homens-e-terapia",
    "titulo": "Homens, terapia e o que a gente aprendeu a não dizer",
    "resumo": "Algumas coisas que aprendi, na clínica e no mestrado, sobre homens e psicoterapia.",
    "data": "2026-12-10",
    "corpo": """
      <p>Quando comecei a me interessar por psicoterapia com homens, ainda na graduação,
      uma coisa me incomodava. Em cinco anos de curso a gente estudou infância,
      envelhecimento, violência contra a mulher, gestação, mas quase nunca se falava do
      que muda quando quem está sentado na poltrona é um homem. Era como se o homem fosse
      o padrão e, por isso, não precisasse ser pensado. Essa pergunta me acompanhou até o
      mestrado, que acabei dedicando inteiro a ela.</p>

      <p>Muitos homens aprenderam cedo que certas coisas não se dizem. Ninguém senta com
      um menino para explicar isso. Ele vai entendendo aos poucos, numa bronca porque
      chorou na frente dos outros ou no jeito como o pai lidava (ou não lidava) com os
      próprios problemas.</p>

      <p>Na vida adulta, a tristeza costuma chegar com outros nomes: cansaço, irritação,
      insônia, uma dor nas costas que não passa, mais horas no trabalho, mais cerveja no
      fim de semana. O sofrimento está ali, mas não parece algo que se possa levar a
      alguém para ser escutado. E, para quem aprendeu que ser homem é dar conta, pedir
      ajuda soa como fracasso. Por isso muita gente só procura terapia depois que alguma
      coisa grande se rompe.</p>

      <h2>Isso não vem de fábrica</h2>
      <p>Uma ideia que guiou minha pesquisa é que esse jeito de ser homem é aprendido. Ele
      muda de uma geração para outra, de uma família para outra, e cada um vive isso de um
      jeito. Pode parecer conversa de teoria, mas na clínica faz diferença: se foi
      aprendido, dá para rever. Ninguém apaga a própria história, mas dá para olhar para
      ela de outro lugar.</p>
      <p>E isso pesa em muita coisa. No casamento, na relação com os filhos, no trabalho,
      na hora de lidar com uma perda.</p>

      <h2>O que acontece na terapia</h2>
      <p>Raramente um homem chega dizendo que quer falar sobre masculinidade. Ele chega
      porque a namorada foi embora, porque não está dormindo, porque explodiu com alguém e
      não entendeu de onde veio aquilo. Começar assim está ótimo. Às vezes o tema da
      masculinidade aparece no meio do caminho, às vezes não aparece, e tudo bem. A ideia é
      que ele encontre ali um lugar para pensar a própria vida com um pouco mais de
      liberdade.</p>
      <p>Também aprendi que não cabe a mim dizer como um homem deveria ser. Se eu chego com
      um modelo pronto do homem ideal, só troco uma regra por outra. O caminho é de quem
      está em análise. Meu trabalho é ajudar a abrir espaço para que ele consiga escolher,
      em vez de só repetir.</p>
      <p>Não é sempre confortável. Mexer no que a gente aprendeu como certo dá trabalho, e às
      vezes, antes de aliviar, incomoda mais. Também não anda em linha reta: a pessoa volta
      aos mesmos assuntos várias vezes. Gosto de pensar nisso como uma espiral. Parece que
      se está andando em círculos, até que um dia se percebe que já não se está no mesmo
      ponto.</p>

      <h2>Se você está pensando em começar</h2>
      <p>Não precisa ter a frase pronta nem saber direito o que sente. Dizer "eu não sei bem
      por que estou aqui" é um começo tão bom quanto qualquer outro.</p>
""",
}]
for t in TEXTOS:
    artigo = {"@type": "Article", "headline": t["titulo"], "description": t["resumo"],
              "datePublished": t["data"], "dateModified": t["data"], "inLanguage": "pt-BR",
              "author": {"@id": BASE + "#mateus"}, "publisher": {"@id": BASE + "#consultorio"},
              "mainEntityOfPage": BASE + "textos/" + t["slug"] + "/"}
    dia = date.fromisoformat(t["data"])
    meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
             "setembro", "outubro", "novembro", "dezembro"]
    t["data_ext"] = f"{dia.day} de {meses[dia.month - 1]} de {dia.year}"
    PAGINAS.append(pagina(
        f"textos/{t['slug']}/",
        f"{t['titulo']} | Mateus Lerbach, Psicólogo",
        t["resumo"],
        topo("Textos", t["titulo"], t["resumo"]) + f"""
  <article class="section">
    <div class="container prose">
      <p class="byline">Por Mateus Brandão Lerbach, psicólogo ({CRP}) · {t['data_ext']}</p>
{t['corpo']}
      <p class="prose__links">Veja também: <a href="../../terapia-para-homens/">homens, masculinidade e vida emocional</a>
      · <a href="../../primeira-sessao/">como funciona a primeira sessão</a></p>
    </div>
  </article>""",
        schema_extra=[artigo], data_mod=t["data"],
    ))

PAGINAS.append(pagina(
    "textos/",
    "Textos sobre psicanálise, clínica e masculinidades | Mateus Lerbach",
    "Textos de Mateus Lerbach, psicólogo (CRP 01/26219), sobre psicanálise, clínica, gênero e masculinidades.",
    topo("Textos", "Textos", "Escritos sobre clínica, psicanálise e masculinidades.") + """
  <section class="section">
    <div class="container prose">
""" + "\n".join(f"""      <article class="text-item">
        <p class="byline">{t['data_ext']}</p>
        <h2><a href="{t['slug']}/">{t['titulo']}</a></h2>
        <p>{t['resumo']}</p>
      </article>""" for t in TEXTOS) + """
    </div>
  </section>""",
))

# ---- Privacidade (só existe quando há medição)
if GA_ID:
    PAGINAS.append(pagina(
        "privacidade/",
        "Privacidade | Mateus Lerbach, Psicólogo",
        "Quais dados este site usa, para quê e como recusar. Mateus Lerbach, psicólogo (CRP 01/26219).",
        topo("Privacidade", "Privacidade", "Quais dados este site usa, para quê e como recusar.") + f"""
  <section class="section">
    <div class="container prose">
      <h2>O que o site mede</h2>
      <p>Se você aceitar os cookies, uso o Google Analytics para saber quantas pessoas visitam o site, quais
      páginas abrem, se vieram de um anúncio e se clicaram no botão do WhatsApp. Esses dados ajudam
      a entender se o site está sendo encontrado.</p>
      <p>Se você recusar, o Google Analytics não é carregado, e o site funciona do mesmo jeito.</p>
      <h2>O que o site não faz</h2>
      <p>Não envio ao Google seu nome, seu telefone, seu e-mail nem o que você escreve. Também não uso
      a sua visita para mostrar anúncios a você em outros sites.</p>
      <h2>Formulário e WhatsApp</h2>
      <p>O formulário da página inicial apenas abre o seu aplicativo de e-mail, e nada fica guardado no site. As
      conversas por WhatsApp e e-mail seguem também as regras desses serviços. Por isso, sugiro não contar
      detalhes pessoais por mensagem: isso fica para a sessão.</p>
      <h2>Seus direitos</h2>
      <p>Você pode mudar de ideia a qualquer momento no link “Rever cookies”, no fim da página. Para perguntar sobre
      seus dados ou pedir que sejam apagados, como prevê a Lei Geral de Proteção de Dados (LGPD), escreva para
      <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      <p class="byline">Responsável: {NOME}, psicólogo, {CRP}.</p>
    </div>
  </section>""", cta=False))

# ---------------------------------------------------------------- arquivos de busca
mapa = "\n".join(
    f"  <url><loc>{BASE}{c}</loc><lastmod>{d}</lastmod></url>" for c, d in PAGINAS)
(RAIZ / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + mapa + "\n</urlset>\n",
    encoding="utf-8")

(RAIZ / "robots.txt").write_text(
    "# Buscadores e assistentes de IA são bem-vindos\n"
    "User-agent: *\nAllow: /\n\n"
    f"Sitemap: {BASE}sitemap.xml\n", encoding="utf-8")

(RAIZ / "llms.txt").write_text(f"""# Mateus Lerbach | Psicólogo

> {APRESENTACAO}

- Abordagem: psicanalítica. Sessões semanais de até 50 minutos.
- Público: adolescentes (a partir de 14 anos) e adultos, de todos os gêneros. Para menores de 18 anos, com autorização de responsável.
- Modalidades: online por videochamada para todo o Brasil; presencial em Brasília (DF), no Liberty Mall, Asa Norte.
- Horário: segunda a sexta, das 9h às 19h (Brasília), com hora marcada.
- Atendimento particular (sem convênio). Recibo para Imposto de Renda e para o paciente pedir reembolso ao próprio plano de saúde (o pedido é responsabilidade do paciente).
- Campo de pesquisa: psicoterapia, gênero e masculinidades (dissertação sobre psicoterapia com homens adultos).
- Contato: WhatsApp (61) 99295-4498 · {EMAIL} · Instagram @psimateuslerbach

## Páginas

- [Psicanálise online]({BASE}psicanalise-online/): como funciona o atendimento por videochamada
- [Presencial em Brasília]({BASE}psicologo-brasilia/): atendimento em consultório
- [Homens e masculinidade]({BASE}terapia-para-homens/): campo de pesquisa e atuação
- [Como funciona]({BASE}primeira-sessao/): do primeiro contato ao horário semanal
- [Perguntas frequentes]({BASE}perguntas-frequentes/)
- [Formação e trajetória]({BASE}sobre/)
- [Textos]({BASE}textos/)
""", encoding="utf-8")

print(f"{len(PAGINAS)} páginas geradas.")
