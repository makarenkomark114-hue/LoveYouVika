const cursorGlow = document.querySelector('.cursor-glow');
document.addEventListener('mousemove', (event) => {
  cursorGlow.style.left = `${event.clientX}px`;
  cursorGlow.style.top = `${event.clientY}px`;
  document.documentElement.style.setProperty('--mx', `${(event.clientX / window.innerWidth - 0.5) * 10}px`);
  document.documentElement.style.setProperty('--my', `${(event.clientY / window.innerHeight - 0.5) * 10}px`);
});

const progressBar = document.querySelector('.scroll-progress');
const updateProgress = () => {
  const scrollTop = window.scrollY;
  const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
  const progress = maxScroll > 0 ? (scrollTop / maxScroll) * 100 : 0;
  progressBar.style.width = `${progress}%`;
};
window.addEventListener('scroll', updateProgress, { passive: true });
window.addEventListener('resize', updateProgress);
updateProgress();

const revealItems = document.querySelectorAll('.reveal');
const observer = 'IntersectionObserver' in window ? new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add('show');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.12 }) : null;

revealItems.forEach((item) => {
  if (observer) {
    observer.observe(item);
  } else {
    item.classList.add('show');
  }
});

const heartsLayer = document.getElementById('hearts-layer');
const createHearts = () => {
  const count = 24;
  for (let i = 0; i < count; i += 1) {
    const heart = document.createElement('div');
    heart.className = 'sparkle';
    heart.textContent = '♥';
    heart.style.left = `${Math.random() * 100}%`;
    heart.style.top = `${Math.random() * 100}%`;
    const size = 10 + Math.random() * 16;
    heart.style.fontSize = `${size}px`;
    heart.style.opacity = `${0.2 + Math.random() * 0.7}`;
    heart.style.animation = `floatHeart ${4 + Math.random() * 6}s linear infinite`;
    heart.style.setProperty('--drift-x', `${(Math.random() - 0.5) * 180}px`);
    heartsLayer.appendChild(heart);
  }
};
createHearts();

const canvas = document.getElementById('bg-particles');
const ctx = canvas.getContext('2d');
const particles = [];
const resizeCanvas = () => {
  canvas.width = window.innerWidth * window.devicePixelRatio;
  canvas.height = window.innerHeight * window.devicePixelRatio;
  ctx.setTransform(window.devicePixelRatio, 0, 0, window.devicePixelRatio, 0, 0);
  createParticles();
};
const createParticles = () => {
  particles.length = 0;
  const count = Math.min(110, Math.floor(window.innerWidth / 12));
  for (let i = 0; i < count; i += 1) {
    particles.push({
      x: Math.random() * window.innerWidth,
      y: Math.random() * window.innerHeight,
      r: Math.random() * 1.6 + 0.4,
      dx: (Math.random() - 0.5) * 0.35,
      dy: (Math.random() - 0.5) * 0.35,
      alpha: Math.random() * 0.7 + 0.2
    });
  }
};
const drawParticles = () => {
  ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);
  particles.forEach((p) => {
    p.x += p.dx;
    p.y += p.dy;
    if (p.x < -2 || p.x > window.innerWidth + 2) p.dx *= -1;
    if (p.y < -2 || p.y > window.innerHeight + 2) p.dy *= -1;
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(255,255,255,${p.alpha})`;
    ctx.fill();
  });
  requestAnimationFrame(drawParticles);
};
window.addEventListener('resize', resizeCanvas);
resizeCanvas();
drawParticles();
