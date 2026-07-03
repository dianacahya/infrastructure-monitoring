// DianaDevs - Interactive JS

document.addEventListener('DOMContentLoaded', function () {

  // Auto-dismiss alerts
  document.querySelectorAll('.alert').forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'opacity 0.5s, transform 0.5s';
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-8px)';
      setTimeout(() => alert.remove(), 500);
    }, 4000);
  });

  // Animate stat values (count up)
  document.querySelectorAll('.stat-value').forEach(el => {
    const target = parseInt(el.textContent);
    if (isNaN(target) || target === 0) return;
    let current = 0;
    const step = Math.max(1, Math.floor(target / 30));
    const timer = setInterval(() => {
      current = Math.min(current + step, target);
      el.textContent = current;
      if (current >= target) clearInterval(timer);
    }, 30);
  });

  // Animate uptime bar on load
  const bar = document.querySelector('.uptime-bar-fill');
  if (bar) {
    const width = bar.style.width;
    bar.style.width = '0%';
    setTimeout(() => { bar.style.width = width; }, 100);
  }

  // Ripple effect on buttons
  document.querySelectorAll('.btn').forEach(btn => {
    btn.addEventListener('click', function(e) {
      const ripple = document.createElement('span');
      ripple.style.cssText = `
        position:absolute; border-radius:50%; background:rgba(255,255,255,0.2);
        width:10px; height:10px; pointer-events:none;
        left:${e.offsetX - 5}px; top:${e.offsetY - 5}px;
        transform:scale(0); transition:transform 0.5s, opacity 0.5s;
      `;
      this.appendChild(ripple);
      setTimeout(() => { ripple.style.transform = 'scale(20)'; ripple.style.opacity = '0'; }, 10);
      setTimeout(() => ripple.remove(), 600);
    });
  });

  // Table row click highlight
  document.querySelectorAll('tbody tr').forEach(row => {
    row.style.cursor = 'pointer';
    row.addEventListener('click', function() {
      const link = this.querySelector('a');
      if (link) link.click();
    });
  });

  // Active nav highlight based on URL
  const path = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(link => {
    if (link.getAttribute('href') && path.includes(link.getAttribute('href').split('/')[1])) {
      link.classList.add('active');
    }
  });

  // Tooltip on badge hover
  document.querySelectorAll('[data-tooltip]').forEach(el => {
    el.addEventListener('mouseenter', function() {
      const tip = document.createElement('div');
      tip.className = 'tooltip';
      tip.textContent = this.dataset.tooltip;
      tip.style.cssText = 'position:absolute;background:#1a1a2e;color:#f1f0ff;padding:4px 10px;border-radius:6px;font-size:11px;pointer-events:none;z-index:9999;border:1px solid rgba(139,92,246,0.3);white-space:nowrap;';
      document.body.appendChild(tip);
      const rect = this.getBoundingClientRect();
      tip.style.top = (rect.top - 32 + window.scrollY) + 'px';
      tip.style.left = (rect.left + rect.width/2 - tip.offsetWidth/2) + 'px';
      this._tip = tip;
    });
    el.addEventListener('mouseleave', function() {
      if (this._tip) { this._tip.remove(); this._tip = null; }
    });
  });

});
