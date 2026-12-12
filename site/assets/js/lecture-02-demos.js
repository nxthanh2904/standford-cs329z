/* Optional, local illustrations. Static examples remain in the lesson. */
(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const decoding = byId('decoding-playground');
  if (decoding) {
    const base = [0.5, 0.25, 0.15, 0.1];
    const names = ['A', 'B', 'C', 'D'];
    const temperature = byId('decode-temperature');
    const mode = byId('decode-mode');
    const k = byId('decode-k');
    const p = byId('decode-p');
    let weights = [];
    const update = () => {
      const t = Number(temperature.value);
      const scores = base.map(x => Math.pow(x, 1 / t));
      const total = scores.reduce((a, b) => a + b, 0);
      const probabilities = scores.map(x => x / total);
      let cumulative = 0;
      weights = probabilities.map((probability, i) => {
        const keep = mode.value === 'all' ||
          (mode.value === 'greedy' && i === 0) ||
          (mode.value === 'k' && i < Number(k.value)) ||
          (mode.value === 'p' && cumulative < Number(p.value) - 1e-12);
        cumulative += probability;
        return keep ? probability : 0;
      });
      const kept = weights.reduce((a, b) => a + b, 0);
      weights = weights.map(x => x / kept);
      byId('decode-temperature-value').textContent = t.toFixed(1);
      byId('decode-p-value').textContent = Number(p.value).toFixed(2);
      k.disabled = mode.value !== 'k';
      p.disabled = mode.value !== 'p';
      const distribution = byId('decode-distribution');
      distribution.replaceChildren();
      weights.forEach((weight, i) => {
        const row = document.createElement('p');
        row.className = 'llm-probability';
        row.textContent = `${names[i]}: ${(weight * 100).toFixed(2)}%${weight === 0 ? ' · loại' : ''}`;
        const bar = document.createElement('span');
        bar.className = 'llm-bar';
        bar.setAttribute('aria-hidden', 'true');
        const fill = document.createElement('span');
        fill.style.width = `${weight * 100}%`;
        bar.append(fill); row.append(bar); distribution.append(row);
      });
      byId('decode-sampled').textContent = '';
    };
    [temperature, mode, k, p].forEach(input => input.addEventListener('input', update));
    byId('decode-sample').addEventListener('click', () => {
      const random = Math.random();
      let cumulative = 0;
      let selected = weights.findIndex(weight => (cumulative += weight) > random);
      if (selected < 0) selected = weights.map(x => x > 0).lastIndexOf(true);
      byId('decode-sampled').textContent = `Token được chọn: ${names[selected]}`;
    });
    byId('decode-reset').addEventListener('click', () => {
      temperature.value = '1'; mode.value = 'all'; k.value = '2'; p.value = '0.8'; update();
    });
    update();
  }
  const calculator = byId('kv-calculator');
  if (calculator) {
    const defaults = { layers: 32, heads: 8, dim: 128, batch: 1, length: 32768, bytes: 2 };
    const fields = Object.keys(defaults).map(name => byId(`kv-${name}`));
    const update = () => {
      const result = byId('kv-result');
      if (fields.some(field => !field.checkValidity() || !Number.isInteger(Number(field.value)) || Number(field.value) <= 0)) {
        result.textContent = 'Nhập số nguyên dương trong giới hạn của từng trường.'; return;
      }
      const bytes = 2 * fields.reduce((product, field) => product * Number(field.value), 1);
      const perToken = bytes / Number(byId('kv-length').value) / Number(byId('kv-batch').value);
      result.textContent = `KV cache: ${(bytes / 2 ** 30).toFixed(3)} GiB; mỗi token trong một sequence: ${(perToken / 1024).toFixed(2)} KiB.`;
    };
    fields.forEach(field => field.addEventListener('input', update));
    byId('kv-reset').addEventListener('click', () => {
      Object.entries(defaults).forEach(([name, value]) => { byId(`kv-${name}`).value = value; }); update();
    });
    update();
  }
})();
