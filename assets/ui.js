const root = document.documentElement;
const themeButton = document.getElementById('theme');
const menuButton = document.getElementById('menu');
const nav = document.getElementById('site-nav');

function readPreference(key) {
  try { return localStorage.getItem(key); } catch { return null; }
}
function savePreference(key, value) {
  try { localStorage.setItem(key, value); } catch { /* The page works without storage. */ }
}

/* Theme */
function applyTheme(theme) {
  root.dataset.theme = theme;
  themeButton.setAttribute('aria-pressed', String(theme === 'dark'));
}
applyTheme(readPreference('ssa-theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'));
themeButton.addEventListener('click', () => {
  const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme(next);
  savePreference('ssa-theme', next);
});

/* Language: separate static pages are an intentional design choice.
   Reopen the entry page later and the saved language is restored. */
const languages = ['kk', 'ru', 'en'];
const savedLanguage = readPreference('ssa-language');
if (root.lang === "en" && savedLanguage && savedLanguage !== root.lang && languages.includes(savedLanguage)) {
  location.replace((savedLanguage === 'en' ? 'index' : savedLanguage) + '.html' + location.hash);
}

const anchors = Array.from(document.querySelectorAll('main[id], section[id]'));
document.querySelectorAll('[data-language]').forEach(link => {
  link.addEventListener('click', () => {
    const active = anchors.filter(section => section.getBoundingClientRect().top <= innerHeight * 0.35).pop();
    link.hash = active ? active.id : 'main';
    savePreference('ssa-language', link.dataset.language);
  });
});

/* Mobile menu */
function setMenu(open) {
  nav.classList.toggle('open', open);
  menuButton.setAttribute('aria-expanded', String(open));
}
menuButton.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
nav.addEventListener('click', event => {
  if (event.target.closest('a')) setMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    setMenu(false);
    menuButton.focus();
  }
});
document.addEventListener('click', event => {
  if (nav.classList.contains('open') && !event.target.closest('header')) setMenu(false);
});


/* Email is assembled in the browser so it is not a plain-text target for scrapers. */
document.querySelectorAll('a[data-user]').forEach(link => {
  const address = link.dataset.user + '@' + link.dataset.domain;
  /* Opens a new message to the address in Outlook on the web (KBTU mail); mailto is the fallback for other clients. */
  link.href = 'https://outlook.office.com/mail/deeplink/compose?to=' + encodeURIComponent(address);
  link.title = link.dataset.label + ': ' + address;
  link.setAttribute('aria-label', link.title);
});

const header = document.querySelector('header');
function syncHeaderHeight() {
  if (!nav.classList.contains('open')) {
    root.style.setProperty('--header-h', header.offsetHeight + 'px');
  }
}
syncHeaderHeight();
new ResizeObserver(syncHeaderHeight).observe(header);

const dialog = document.querySelector('#lightbox');
const fullImage = dialog.querySelector('img');
const caption = dialog.querySelector('figcaption');
const next = dialog.querySelector('.lb-next');
const previous = dialog.querySelector('.lb-prev');
let slides = [];
let slide = 0;
let trigger = null;

function showSlide(step) {
  slide = (slide + step + slides.length) % slides.length;
  const selected = slides[slide];
  fullImage.src = selected.src;
  fullImage.alt = selected.alt;
  caption.textContent = slides.length > 1 ? selected.alt + ' · ' + (slide + 1) + ' / ' + slides.length : selected.alt;
}
document.querySelectorAll('.project-preview, .zoom').forEach(button => {
  button.addEventListener('click', () => {
    trigger = button;
    slides = Array.from(button.querySelectorAll('img'));
    slide = 0;
    showSlide(0);
    dialog.classList.toggle('single', slides.length < 2);
    dialog.showModal();
    dialog.querySelector('.lb-close').focus();
  });
});
previous.addEventListener('click', () => showSlide(-1));
next.addEventListener('click', () => showSlide(1));
dialog.querySelector('.lb-close').addEventListener('click', () => dialog.close());
dialog.addEventListener('keydown', event => {
  if (event.key === 'ArrowLeft') showSlide(-1);
  if (event.key === 'ArrowRight') showSlide(1);
});
dialog.addEventListener('click', event => {
  if (event.target === dialog) dialog.close();
});
dialog.addEventListener('close', () => {
  if (trigger) trigger.focus();
});
