(() => {
  const scenario = document.getElementById('mas-latency');
  const overhead = document.getElementById('mas-overhead');
  const parallelTime = document.getElementById('mas-parallel-time');
  const latencyResult = document.getElementById('mas-latency-result');

  function updateLatency() {
    const coordination = Number(overhead.value);
    const parallel = 12 + coordination;
    const saved = 20 - parallel;
    const comparison = saved === 0
      ? 'Hai cấu hình mất thời gian như nhau.'
      : `Hai Agent ${saved > 0 ? 'nhanh' : 'chậm'} hơn ${Math.abs(saved)} phút.`;
    scenario.style.setProperty('--coordination-time', coordination);
    parallelTime.textContent = `${parallel} phút`;
    latencyResult.textContent = `Phối hợp ${coordination} phút. ${comparison}`;
  }
  overhead.addEventListener('input', updateLatency);
  updateLatency();

  const topologies = document.getElementById('mas-topologies');
  const motion = document.getElementById('mas-motion');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  function setPlaying(playing) {
    topologies.toggleAttribute('data-playing', playing);
    motion.textContent = playing ? 'Tạm dừng chuyển động' : 'Phát chuyển động';
  }
  motion.addEventListener('click', () => {
    setPlaying(!reducedMotion.matches && !topologies.hasAttribute('data-playing'));
  });
  reducedMotion.addEventListener('change', () => setPlaying(false));

  const steps = Array.from(document.querySelectorAll('#mas-lifecycle-steps li'));
  const next = document.getElementById('mas-next');
  const reset = document.getElementById('mas-reset');
  const taskStatus = document.getElementById('mas-task-status');
  let currentStep = 0;

  function showStep() {
    steps.forEach((item, index) => {
      const current = index === currentStep;
      item.classList.toggle('current', current);
      if (current) item.setAttribute('aria-current', 'step');
      else item.removeAttribute('aria-current');
    });
    const label = steps[currentStep].querySelector('.trace-label').textContent;
    taskStatus.textContent = `Bước ${currentStep + 1}/${steps.length}. ${label}.`;
    if (currentStep === steps.length - 1 && document.activeElement === next) reset.focus();
    next.disabled = currentStep === steps.length - 1;
  }
  next.addEventListener('click', () => {
    currentStep++;
    showStep();
  });
  reset.addEventListener('click', () => {
    currentStep = 0;
    showStep();
  });
  showStep();

  const baseline = document.getElementById('mas-baseline');
  const decompose = document.getElementById('mas-decompose');
  const central = document.getElementById('mas-central');
  const decisionResult = document.getElementById('mas-decision-result');

  function updateDecision() {
    if (baseline.value === 'yes') {
      decisionResult.textContent = 'Giữ single-agent khi một Agent đã đạt mục tiêu chất lượng, chi phí và độ trễ.';
    } else if (decompose.value === 'no') {
      decisionResult.textContent = 'Cải thiện single-agent hoặc làm rõ các phần phụ thuộc trước khi chia việc.';
    } else if (central.value === 'yes') {
      decisionResult.textContent = 'Thử Centralized. Nếu workers cần trao đổi trực tiếp, đo thêm Hybrid.';
    } else {
      decisionResult.textContent = 'Thử Independent nếu chỉ cần ghép kết quả cuối. Nếu workers cần tự phối hợp theo tiến độ, đo thêm Decentralized.';
    }
  }
  for (const input of [baseline, decompose, central]) input.addEventListener('change', updateDecision);
  updateDecision();

  for (const control of document.querySelectorAll('.mas-controls')) control.hidden = false;
})();
