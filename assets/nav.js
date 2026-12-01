const button = document.querySelector('.menu');
const nav = document.getElementById('nav');
function setOpen(open) {
  nav.classList.toggle('open', open);
  button.setAttribute('aria-expanded', open);
  button.textContent = open ? 'Close' : 'Menu';
}
button.addEventListener('click', () => setOpen(!nav.classList.contains('open')));
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); button.focus(); }
});
