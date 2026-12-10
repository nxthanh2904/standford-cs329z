document.documentElement.classList.add('js');
  (() => {
    const slideViewer = document.getElementById('slide-viewer');
    const viewerImage = document.getElementById('slide-viewer-image');
    const viewerTitle = document.getElementById('slide-viewer-title');
    document.querySelectorAll('.enlarge-slide').forEach(button => {
      button.addEventListener('click', () => {
        const figure = document.getElementById(button.dataset.slide);
        const original = figure.querySelector('img');
        viewerImage.src = original.src;
        viewerImage.alt = original.alt;
        viewerTitle.textContent = figure.querySelector('.tag').textContent;
        slideViewer.showModal();
      });
    });
    document.getElementById('close-slide-viewer').addEventListener('click', () => slideViewer.close());
    slideViewer.addEventListener('click', event => {
      if (event.target !== slideViewer) return;
      const bounds = slideViewer.getBoundingClientRect();
      if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) slideViewer.close();
    });
    const navigation = document.getElementById('navigation');
    const compactNavigation = window.matchMedia('(max-width: 980px)');
    navigation.open = !compactNavigation.matches;
    compactNavigation.addEventListener('change', event => { navigation.open = !event.matches; });
    const navLinks = Array.from(document.querySelectorAll('.sidebar nav a'));
    const sections = Array.from(document.querySelectorAll('article section[id]'));
    const progress = document.getElementById('reading-progress');
    let scheduled = false;
    const updateReading = () => {
      const height = document.documentElement.scrollHeight - window.innerHeight;
      progress.style.width = (height > 0 ? Math.min(100, Math.max(0, window.scrollY / height * 100)) : 100) + '%';
      let active = sections[0];
      for (const section of sections) { if (section.getBoundingClientRect().top <= 150) active = section; }
      for (const link of navLinks) {
        if (active && link.hash === '#' + active.id) link.setAttribute('aria-current', 'location');
        else link.removeAttribute('aria-current');
      }
      scheduled = false;
    };
    window.addEventListener('scroll', () => {
      if (!scheduled) { scheduled = true; window.requestAnimationFrame(updateReading); }
    }, { passive: true });
    window.addEventListener('resize', updateReading);
    updateReading();
    const steps = Array.from(document.querySelectorAll('#trace-list li'));
    const next = document.getElementById('step-loop');
    const status = document.getElementById('loop-status');
    let step = -1;
    const showStep = () => {
      steps.forEach((item, i) => item.classList.toggle('current', i === step));
      next.disabled = step === steps.length - 1;
      status.textContent = step < 0 ? 'Chưa chọn bước' : 'Đang xem bước ' + (step + 1) + ' / ' + steps.length;
    };
    if (next && status && steps.length) {
      next.addEventListener('click', () => { if (step < steps.length - 1) { step++; showStep(); } });
      const reset = document.getElementById('reset-loop');
      if (reset) reset.addEventListener('click', () => { step = -1; showStep(); });
    }
    const reliabilitySteps = document.getElementById('reliability-steps');
    const reliabilityRate = document.getElementById('reliability-rate');
    if (reliabilitySteps && reliabilityRate) {
      const updateReliability = () => {
        const n = Number(reliabilitySteps.value);
        const p = Number(reliabilityRate.value);
        const probability = 100 * Math.pow(p / 100, n);
        document.getElementById('reliability-n').textContent = n;
        document.getElementById('reliability-p').textContent = p + '%';
        document.getElementById('reliability-result').textContent =
          probability > 0 && probability < 0.01 ? '< 0.01%' : probability.toFixed(2) + '%';
      };
      reliabilitySteps.addEventListener('input', updateReliability);
      reliabilityRate.addEventListener('input', updateReliability);
      updateReliability();
    }
    const printButton = document.getElementById('print-page');
    if (printButton) printButton.addEventListener('click', () => window.print());
    let closedForPrint = [];
    window.addEventListener('beforeprint', () => {
      closedForPrint = Array.from(document.querySelectorAll('article details:not([open])'));
      closedForPrint.forEach(item => { item.open = true; });
    });
    window.addEventListener('afterprint', () => {
      closedForPrint.forEach(item => { item.open = false; });
      closedForPrint = [];
    });
  })();
