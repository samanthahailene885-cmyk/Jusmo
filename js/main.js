// Diaporama héros (accueil)
const slides = document.querySelectorAll('.heros__slide');
if (slides.length > 1 && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  let courant = 0;
  setInterval(() => {
    slides[courant].classList.remove('actif');
    courant = (courant + 1) % slides.length;
    slides[courant].classList.add('actif');
  }, 7000);
}

// Menu mobile
const burger = document.querySelector('.burger');
const menu = document.getElementById('menu');
if (burger && menu) {
  burger.addEventListener('click', () => {
    const ouvert = menu.classList.toggle('ouvert');
    burger.setAttribute('aria-expanded', ouvert);
  });
  menu.addEventListener('click', e => {
    if (e.target.tagName === 'A') {
      menu.classList.remove('ouvert');
      burger.setAttribute('aria-expanded', 'false');
    }
  });
}

// Page active dans la navigation
const page = window.location.pathname.split('/').pop() || 'index.html';
document.querySelectorAll('nav a').forEach(lien => {
  const href = lien.getAttribute('href');
  if (href === page || (page === '' && href === 'index.html')) {
    lien.classList.add('actif');
    lien.setAttribute('aria-current', 'page');
  }
});

// Révélation au scroll
const obs = new IntersectionObserver(entrees => {
  entrees.forEach(e => {
    if (e.isIntersecting) {
      e.target.classList.add('vu');
      obs.unobserve(e.target);
    }
  });
}, { threshold: .15 });
document.querySelectorAll('.monte').forEach(el => obs.observe(el));

// Formulaire (maquette)
const formulaire = document.getElementById('formulaire');
if (formulaire) {
  const dernierEnvoi = { t: 0 };
  formulaire.addEventListener('submit', e => {
    e.preventDefault();
    const honeypot = document.getElementById('website');
    if (honeypot && honeypot.value) return;
    const maintenant = Date.now();
    if (maintenant - dernierEnvoi.t < 5000) return;
    dernierEnvoi.t = maintenant;
    document.getElementById('accuse').classList.add('vu');
    e.target.reset();
  });
}
