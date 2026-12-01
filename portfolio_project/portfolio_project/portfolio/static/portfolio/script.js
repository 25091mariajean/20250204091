// 1. Animate skill bars when they appear on screen
const bars = document.querySelectorAll('.skill-bar');
const observer = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting) { e.target.style.width = e.target.dataset.level + '%'; observer.unobserve(e.target); }
  });
});
bars.forEach(b => observer.observe(b));

// 2. Close the mobile menu after clicking a link
document.querySelectorAll('.retro-nav .nav-link').forEach(link => {
  link.addEventListener('click', () => {
    const menu = document.getElementById('menu');
    if (menu.classList.contains('show')) bootstrap.Collapse.getOrCreateInstance(menu).hide();
  });
});

// 3. Simple check before sending the contact form
const form = document.getElementById('contactForm');
if (form) form.addEventListener('submit', e => {
  const empty = [...form.querySelectorAll('.form-control')].filter(i => !i.value.trim());
  if (empty.length) { e.preventDefault(); empty.forEach(i => i.classList.add('is-invalid')); alert('Favor prenche hotu kampu sira.'); }
});
