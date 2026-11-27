(function () {
  const nav = document.querySelector('.site-nav');
  if (!nav) return;

  const onScroll = () => {
    nav.classList.toggle('is-scrolled', window.scrollY > 8);
  };

  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();

document.body.addEventListener('htmx:configRequest', (e) => {
  e.detail.headers['X-Requested-With'] = 'htmx';
});

(function () {
  const carousel = document.querySelector('[data-carousel]');
  if (!carousel) return;

  const items = Array.from(carousel.querySelectorAll('.testimonial'));
  const dots = Array.from(carousel.querySelectorAll('[data-carousel-dot]'));
  const stage = carousel.querySelector('[data-carousel-stage]');
  const nextBtn = carousel.querySelector('[data-carousel-next]');
  const dotsBar = carousel.querySelector('.testimonial-dots');

  if (!items.length || !stage) return;

  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const VANISH = reduce ? 0 : 260;
  const LOCK = reduce ? 0 : 420;

  let index = 0;
  let busy = false;

  function show(next) {
    if (busy || next === index) return;

    const current = items[index];
    const upcoming = items[next];
    if (!current || !upcoming) return;

    busy = true;
    current.classList.remove('is-active');
    if (!reduce) current.classList.add('is-leaving');

    dots.forEach((dot, i) => {
      const on = i === next;
      dot.classList.toggle('is-active', on);
      if (on) {
        dot.setAttribute('aria-current', 'true');
      } else {
        dot.removeAttribute('aria-current');
      }
    });

    setTimeout(() => {
      current.classList.remove('is-leaving');
      upcoming.classList.add('is-active');
      index = next;
      setTimeout(() => {
        busy = false;
      }, LOCK);
    }, VANISH);
  }

  const advance = () => show((index + 1) % items.length);

  stage.addEventListener('click', advance);
  if (nextBtn) nextBtn.addEventListener('click', advance);

  dots.forEach((dot, i) => {
    dot.addEventListener('click', () => show(i));
  });

  if (dotsBar) {
    dotsBar.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault();
      const dir = e.key === 'ArrowRight' ? 1 : -1;
      const next = (index + dir + items.length) % items.length;
      show(next);
      if (dots[next]) dots[next].focus();
    });
  }
})();

(function () {
  const btn = document.querySelector('[data-back-to-top]');
  if (!btn) return;

  const THRESHOLD = 400;
  const toggle = () => {
    btn.classList.toggle('is-visible', window.scrollY > THRESHOLD);
  };

  window.addEventListener('scroll', toggle, { passive: true });
  toggle();

  btn.addEventListener('click', () => {
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
    btn.blur();
  });
})();

(function () {
  const targets = document.querySelectorAll('[data-slide-in]');
  if (!targets.length) return;

  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (reduce || !('IntersectionObserver' in window)) {
    targets.forEach((el) => el.classList.add('is-revealed'));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-revealed');
        observer.unobserve(entry.target);
      });
    },
    { threshold: 0.2, rootMargin: '0px 0px -40px 0px' }
  );

  targets.forEach((el) => observer.observe(el));
})();

(function () {
  const form = document.getElementById('bookingForm');
  if (!form) return;

  const step1 = document.getElementById('step1');
  const step2 = document.getElementById('step2');
  const confirmation = document.getElementById('confirmation');
  const progressBox = document.querySelector('.booking-progress');
  const stepLabel = document.getElementById('stepLabel');
  const progressFill = document.getElementById('progressFill');

  const nextBtn = document.getElementById('toStep2');
  const backBtn = document.getElementById('toStep1');

  const step1Error = document.getElementById('step1Error');
  const step2Error = document.getElementById('step2Error');

  const services = Array.from(document.querySelectorAll('.service-input'));
  const summaryList = document.getElementById('summaryServices');
  const summaryTotal = document.getElementById('summaryTotal');

  const methodPhone = document.getElementById('methodPhone');
  const methodEmail = document.getElementById('methodEmail');
  const contactValue = document.getElementById('contactValue');
  const contactLabel = document.getElementById('contactValueLabel');
  const preferredDate = document.getElementById('preferredDate');

  const today = new Date();
  const iso = today.toISOString().split('T')[0];
  if (preferredDate) {
    preferredDate.min = iso;
  }

  const kes = new Intl.NumberFormat('en-KE', {
    style: 'currency',
    currency: 'KES',
    maximumFractionDigits: 0,
  });

  function selectedServices() {
    return services.filter((c) => c.checked);
  }

  function updateSummary() {
    const chosen = selectedServices();
    if (summaryList) {
      summaryList.textContent = chosen.length
        ? chosen.map((c) => c.value).join(' · ')
        : 'None selected';
    }
    if (summaryTotal) {
      const total = chosen.reduce((sum, c) => sum + Number(c.dataset.price || 0), 0);
      summaryTotal.textContent = chosen.length ? `Estimated total: ${kes.format(total)}` : '';
    }
  }

  function switchMethod() {
    if (!methodPhone || !contactValue) return;
    const phoneMode = methodPhone.checked;
    contactValue.type = phoneMode ? 'tel' : 'email';
    contactValue.autocomplete = phoneMode ? 'tel' : 'email';
    contactValue.placeholder = phoneMode ? '+254 7XX XXX XXX' : 'name@example.com';
    if (contactLabel) {
      contactLabel.textContent = phoneMode ? 'Phone number' : 'Email address';
    }
    contactValue.value = '';
    if (step2Error) {
      step2Error.hidden = true;
      step2Error.textContent = '';
    }
  }

  function goToStep(n) {
    if (!step1 || !step2) return;
    if (n === 2) {
      step1.hidden = true;
      step2.hidden = false;
      if (stepLabel) stepLabel.textContent = 'Step 2 of 2 — Contact & date';
      if (progressFill) progressFill.style.width = '100%';
      updateSummary();
      const heading2 = document.getElementById('step2Heading');
      if (heading2) heading2.focus({ preventScroll: true });
    } else {
      step2.hidden = true;
      step1.hidden = false;
      if (stepLabel) stepLabel.textContent = 'Step 1 of 2 — Services';
      if (progressFill) progressFill.style.width = '50%';
      const heading1 = document.getElementById('step1Heading');
      if (heading1) heading1.focus({ preventScroll: true });
    }
  }

  function showError(el, message) {
    if (!el) return;
    el.textContent = message;
    el.hidden = false;
  }

  function hideError(el) {
    if (!el) return;
    el.hidden = true;
    el.textContent = '';
  }

  if (nextBtn) {
    nextBtn.addEventListener('click', () => {
      if (selectedServices().length === 0) {
        showError(step1Error, 'Please select at least one service to continue.');
        return;
      }
      hideError(step1Error);
      goToStep(2);
    });
  }

  services.forEach((c) => {
    c.addEventListener('change', () => {
      if (selectedServices().length) hideError(step1Error);
    });
  });

  if (backBtn) {
    backBtn.addEventListener('click', () => {
      hideError(step2Error);
      goToStep(1);
    });
  }

  if (methodPhone) methodPhone.addEventListener('change', switchMethod);
  if (methodEmail) methodEmail.addEventListener('change', switchMethod);

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    hideError(step2Error);

    const value = contactValue ? contactValue.value.trim() : '';
    const phoneMode = methodPhone ? methodPhone.checked : true;

    if (!value) {
      showError(
        step2Error,
        phoneMode ? 'Please enter a phone number.' : 'Please enter an email address.'
      );
      if (contactValue) contactValue.focus();
      return;
    }

    if (phoneMode) {
      if (!/^[+0-9()\s-]{9,}$/.test(value)) {
        showError(step2Error, 'Please enter a valid phone number.');
        if (contactValue) contactValue.focus();
        return;
      }
    } else {
      if (!contactValue.checkValidity() || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) {
        showError(step2Error, 'Please enter a valid email address.');
        if (contactValue) contactValue.focus();
        return;
      }
    }

    if (!preferredDate || !preferredDate.value) {
      showError(step2Error, 'Please choose a preferred date.');
      if (preferredDate) preferredDate.focus();
      return;
    }

    if (preferredDate.value < iso) {
      showError(step2Error, 'Please choose today or a future date.');
      if (preferredDate) preferredDate.focus();
      return;
    }

    form.hidden = true;
    if (progressBox) progressBox.hidden = true;
    if (confirmation) confirmation.hidden = false;
    const confirmHeading = document.getElementById('confirmationHeading');
    if (confirmHeading) confirmHeading.focus({ preventScroll: true });
  });
})();
