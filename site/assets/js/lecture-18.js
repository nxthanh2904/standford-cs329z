(() => {
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  function enable(figure) {
    figure.dataset.enhanced = '';
    figure.querySelectorAll('[data-coding-interactive]').forEach(element => {
      element.hidden = false;
    });
  }

  function setupLoop(figure) {
    const allSteps = [...figure.querySelectorAll('.coding-steps li')];
    const scenarios = figure.querySelector('fieldset');
    const nodes = [...figure.querySelectorAll('[data-loop-node]')];
    const links = [...figure.querySelectorAll('.coding-link i')];
    const state = figure.querySelector('#csv-loop-state');
    const previous = figure.querySelector('#csv-loop-prev');
    const next = figure.querySelector('#csv-loop-next');
    const play = figure.querySelector('#csv-loop-play');
    const reset = figure.querySelector('#csv-loop-reset');
    const [stepCount, announcement] = figure.querySelector('#csv-loop-status').children;
    let index = 0;
    let playback = null;

    function scenarioSteps() {
      const scenario = scenarios.querySelector('input:checked').value;
      return allSteps.filter(step => !step.dataset.scenario || step.dataset.scenario === scenario);
    }

    let steps = scenarioSteps();

    function render() {
      const step = steps[index];
      const direction = step.dataset.direction;
      figure.dataset.direction = direction;
      allSteps.forEach(item => {
        if (item === step) item.setAttribute('aria-current', 'step');
        else item.removeAttribute('aria-current');
      });
      const activeNode = direction === 'outbound' ? 'terminal' : 'model';
      nodes.forEach(node => node.classList.toggle('is-active', node.dataset.loopNode === activeNode));
      state.textContent = step.dataset.csv;
      stepCount.textContent = `Bước ${index + 1}/${steps.length}`;
      announcement.textContent = `. ${step.querySelector('strong').textContent}.`;
      previous.setAttribute('aria-disabled', String(index === 0));
      next.setAttribute('aria-disabled', String(index === steps.length - 1));

      links.forEach(link => link.getAnimations().forEach(animation => animation.cancel()));
      if (reducedMotion.matches || direction === 'initial') return;
      const returning = direction === 'inbound';
      const route = returning ? [...links].reverse() : links;
      route.forEach((link, position) => {
        link.animate(
          [
            {left: '0px', opacity: 0},
            {opacity: 1, offset: 0.16},
            {opacity: 1, offset: 0.84},
            {left: 'calc(100% - 8px)', opacity: 0},
          ],
          {duration: 270, delay: position * 255, direction: returning ? 'reverse' : 'normal'}
        );
      });
    }

    function stop() {
      window.clearTimeout(playback);
      playback = null;
      play.textContent = 'Phát tuần tự';
    }

    function advance() {
      index += 1;
      render();
      if (index === steps.length - 1) {
        stop();
      } else {
        playback = window.setTimeout(advance, 2900);
      }
    }

    function goTo(position) {
      if (position < 0 || position >= steps.length) return;
      stop();
      index = position;
      render();
    }

    previous.addEventListener('click', () => goTo(index - 1));
    next.addEventListener('click', () => goTo(index + 1));
    reset.addEventListener('click', () => goTo(0));
    scenarios.addEventListener('change', () => {
      steps = scenarioSteps();
      goTo(0);
    });
    play.addEventListener('click', () => {
      if (playback !== null || reducedMotion.matches) {
        stop();
        return;
      }
      play.textContent = 'Tạm dừng';
      if (index === steps.length - 1) {
        index = 0;
        render();
        playback = window.setTimeout(advance, 2900);
      } else {
        advance();
      }
    });
    reducedMotion.addEventListener('change', () => {
      stop();
      links.forEach(link => link.getAnimations().forEach(animation => animation.cancel()));
    });

    render();
    enable(figure);
  }

  function choose(items, size) {
    if (size === 0) return [[]];
    if (items.length < size) return [];
    const [first, ...rest] = items;
    const including = choose(rest, size - 1).map(group => [first, ...group]);
    return [...including, ...choose(rest, size)];
  }

  function passAtK(n, c, k) {
    if (k > n - c) return 1;
    let allFail = 1;
    for (let i = 0; i < k; i += 1) {
      allFail *= (n - c - i) / (n - i);
    }
    return 1 - allFail;
  }

  function setupPassAtK(figure) {
    const controls = figure.querySelector('fieldset');
    const [total, correct, selection] = controls.querySelectorAll('input');
    const sampleList = figure.querySelector('#csv-passk-samples');
    const groupColumns = figure.querySelector('#csv-passk-groups');
    const good = figure.querySelector('#csv-passk-good');
    const bad = figure.querySelector('#csv-passk-bad');
    const score = figure.querySelector('#csv-passk-score');
    const graph = figure.querySelector('.coding-curve');
    const curve = graph.querySelector('polyline');
    const marker = graph.querySelector('line');
    const end = graph.querySelector('#csv-passk-max');
    const percent = new Intl.NumberFormat('vi', {style: 'percent', maximumFractionDigits: 2});

    function render() {
      const n = total.valueAsNumber;
      correct.max = selection.max = n;
      const c = correct.valueAsNumber;
      const k = selection.valueAsNumber;
      for (const input of [total, correct, selection]) {
        input.parentElement.querySelector('[data-range-value]').textContent = input.value;
      }

      const samples = Array.from({length: n}, (_, i) => ({
        name: n <= 6 ? 'ABCDEF'[i] : String(i + 1),
        passed: i < c,
      }));
      sampleList.replaceChildren(...samples.map(sample => {
        const item = document.createElement('li');
        item.dataset.result = sample.passed ? 'pass' : 'fail';
        item.textContent = `${sample.name} ${sample.passed ? 'Đạt' : 'Lỗi'}`;
        return item;
      }));

      const x = index => 4 + index * 292 / Math.max(1, n - 1);
      const points = samples.map((_, index) => `${x(index)},${96 - 92 * passAtK(n, c, index + 1)}`);
      curve.setAttribute('points', points.join(' '));
      marker.setAttribute('x1', x(k - 1));
      marker.setAttribute('x2', x(k - 1));
      end.textContent = n;
      score.textContent = `pass@${k} = ${percent.format(passAtK(n, c, k))}. ${c} trong ${n} mẫu đạt.`;

      groupColumns.hidden = n > 6;
      if (groupColumns.hidden) return;

      good.replaceChildren();
      bad.replaceChildren();
      for (const group of choose(samples, k)) {
        const names = group.map(sample => sample.name);
        const item = document.createElement('li');
        item.textContent = names.join('');
        item.setAttribute('aria-label', names.join(', '));
        const hasPass = group.some(sample => sample.passed);
        (hasPass ? good : bad).append(item);
      }
      score.textContent += ` ${bad.childElementCount} nhóm toàn lời giải lỗi.`;
    }

    controls.addEventListener('input', render);
    render();
    enable(figure);
  }

  function setupPatchCheck(figure) {
    const rows = [...figure.querySelectorAll('[data-patch]')];
    const stages = [...figure.querySelectorAll('.coding-ci-flow li')];
    const status = figure.querySelector('#csv-patch-status');

    function render(animate = false) {
      const selection = figure.querySelector('input:checked').value;
      const row = rows.find(item => item.dataset.patch === selection);
      rows.forEach(item => item.toggleAttribute('data-selected', item === row));
      const checks = [...row.querySelectorAll('td')];
      const pass = checks.every(check => check.dataset.result === 'pass');
      if (selection === 'base') {
        status.textContent = 'Trước khi sửa, CSV lỗi và JSON đang đạt.';
      } else {
        status.textContent = pass
          ? 'Resolved. Test CSV chuyển sang đạt và test JSON vẫn đạt.'
          : 'Chưa resolved. Test CSV chuyển sang đạt nhưng test JSON bị hồi quy.';
      }

      const sequence = [...stages, ...checks];
      sequence.forEach(element => element.getAnimations().forEach(animation => animation.cancel()));
      if (!animate || reducedMotion.matches) return;
      sequence.forEach((element, position) => {
        element.animate(
          [{boxShadow: 'inset 0 -3px #127098'}, {boxShadow: 'inset 0 -3px transparent'}],
          {duration: 450, delay: position * 100}
        );
      });
    }

    figure.querySelector('fieldset').addEventListener('change', () => render(true));
    render();
    enable(figure);
  }

  for (const [id, setup] of [
    ['csv-agent-loop', setupLoop],
    ['csv-passk', setupPassAtK],
    ['csv-patch-check', setupPatchCheck],
  ]) {
    const figure = document.getElementById(id);
    if (figure) setup(figure);
  }
})();
