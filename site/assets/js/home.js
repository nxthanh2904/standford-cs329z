/* A finite, user-driven illustration; no network or persistent storage. */
(() => {
  const filter = document.querySelector('#lesson-filter');
  const controls = document.querySelector('.catalog-filter');
  const schedule = document.querySelector('#course-schedule');
  const result = document.querySelector('#filter-result');
  if (!filter || !controls || !schedule || !result) return;
  const rows = [...schedule.querySelectorAll('[data-status]')];
  const applyFilter = () => {
    const readyOnly = filter.value === 'ready';
    rows.forEach(row => { row.hidden = readyOnly && row.dataset.status !== 'ready'; });
    const count = rows.filter(row => !row.hidden).length;
    result.textContent = readyOnly
      ? `Đang hiển thị ${count} bài đã biên soạn.`
      : `Đang hiển thị tất cả ${count} bài học.`;
  };
  controls.hidden = false;
  filter.addEventListener('change', applyFilter);
  window.addEventListener('pageshow', applyFilter);
  applyFilter();
})();

(() => {
  const nodes = [...document.querySelectorAll('[data-step]')];
  const description = document.querySelector('#step-description');
  const number = document.querySelector('#step-number');
  const next = document.querySelector('.next-step');
  const core = document.querySelector('.agent-core');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const descriptions = [
    'Quan sát yêu cầu và trạng thái môi trường để biết cần giải quyết điều gì.',
    'Dựa trên mục tiêu và thông tin đã có, mô hình chọn bước tiếp theo hoặc quyết định dừng.',
    'Dùng công cụ để tác động lên môi trường. Kết quả trở thành thông tin cho vòng quan sát mới.'
  ];
  if (!description || !number || !next || nodes.length !== 3) return;
  let current = 0;
  let pulse;
  function selectStep(index) {
    current = index;
    nodes.forEach((node, i) => node.setAttribute('aria-pressed', String(i === index)));
    description.textContent = descriptions[index];
    number.textContent = `${String(index + 1).padStart(2, '0')} / 03`;
    if (pulse) pulse.cancel();
    if (!reducedMotion.matches && core && typeof core.animate === 'function') {
      pulse = core.animate([
        { boxShadow: '0 0 0 10px #edf2fc, 0 0 0 11px #dce5f6' },
        { boxShadow: '0 0 0 17px #e2eafb, 0 0 0 18px #c3d1f3' },
        { boxShadow: '0 0 0 10px #edf2fc, 0 0 0 11px #dce5f6' }
      ], { duration: 450, easing: 'ease-out' });
    }
  }
  nodes.forEach((node, i) => node.addEventListener('click', () => selectStep(i)));
  next.addEventListener('click', () => selectStep((current + 1) % nodes.length));
  reducedMotion.addEventListener('change', () => { if (pulse) pulse.cancel(); });
})();
