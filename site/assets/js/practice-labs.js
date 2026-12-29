/* Author-created deterministic exercises. No model, network or persistent storage. */
(() => {
  'use strict';
  const list = (target, lines) => {
    target.replaceChildren(...lines.map(text => {
      const li = document.createElement('li');
      li.textContent = text;
      return li;
    }));
  };
  const trace = document.querySelector('[data-practice="trace"]');
  if (trace) {
    const get = name => trace.querySelector(`[data-trace="${name}"]`);
    const scenarios = {
      success: [
        ['search() · tìm', 'ok: mã ghi chú fixture:comparison', 'search → ok: mã ghi chú fixture:comparison'],
        ['read() · đọc', 'ok: Ở ví dụ này, CoT trả lời trong một lượt. ReAct có thể dùng kết quả tra cứu để chọn bước tiếp theo.', 'read → ok: Ở ví dụ này, CoT trả lời trong một lượt. ReAct có thể dùng kết quả tra cứu để chọn bước tiếp theo.'],
        ['final', 'Trả lời · Trong ví dụ này, CoT trả lời một lượt. ReAct xem kết quả tra cứu rồi chọn bước tiếp theo.', null]
      ],
      recovery: [
        ['read() · đọc', 'Lỗi đọc · chưa có mã ghi chú; hãy tìm trước.', 'read → Lỗi đọc · chưa có mã ghi chú'],
        ['search() · tìm', 'ok: mã ghi chú fixture:comparison', 'search → ok: mã ghi chú fixture:comparison'],
        ['read() · đọc', 'ok: Ở ví dụ này, CoT trả lời trong một lượt. ReAct có thể dùng kết quả tra cứu để chọn bước tiếp theo.', 'read → ok: Ở ví dụ này, CoT trả lời trong một lượt. ReAct có thể dùng kết quả tra cứu để chọn bước tiếp theo.'],
        ['final', 'Trả lời · Trong ví dụ này, CoT trả lời một lượt. ReAct xem kết quả tra cứu rồi chọn bước tiếp theo.', null]
      ],
      loop: Array.from({length: 3}, () => ['search() · tìm', 'ok: mã ghi chú fixture:comparison; chưa đọc nội dung.', 'search → ok: mã ghi chú fixture:comparison']),
      early: [['final', 'Trả lời · ReAct dùng công cụ. Chưa có bằng chứng đã đọc.', null]]
    };
    let step, events, history, tools;
    const reset = () => {
      step = 0; tools = 0;
      history = ['Quy tắc: chỉ được đọc tài liệu, tối đa 3 lượt.', 'Bạn: ReAct khác CoT ở đâu?'];
      events = ['Bạn: ReAct khác CoT ở đâu?'];
      list(get('messages'), history); list(get('events'), events);
      get('status').textContent = 'Chưa chạy · 0/3 lượt · 0 lần dùng công cụ.';
      get('next').disabled = false; get('feedback').textContent = ''; get('prediction').value = '';
    };
    get('next').addEventListener('click', () => {
      const script = scenarios[get('scenario').value];
      // Render the input BEFORE appending the current response and observation.
      list(get('messages'), [...history]);
      const [decision, result, observation] = script[step];
      events.push(`Lượt ${step + 1}: ${decision}`, result);
      history.push(`Agent: ${decision}`);
      if (observation) { tools++; history.push(`Kết quả · Observation: ${observation}`); }
      step++;
      const done = decision === 'final';
      const exhausted = !done && step === 3;
      const state = done ? 'model_finished' : exhausted ? 'budget_exhausted' : 'Đang chạy';
      const reason = done ? 'Đã trả lời' : exhausted ? 'Hết lượt' : 'Đang chạy';
      get('status').textContent = `${reason} · ${step}/3 lượt · ${tools} lần dùng công cụ (${state})`;
      if (exhausted) events.push('Đã hết ba lượt. Agent dừng tại đây.');
      list(get('events'), events);
      get('next').disabled = done || exhausted;
    });
    get('check').addEventListener('click', () => {
      const finished = ['success', 'early'].includes(get('scenario').value);
      const expected = finished ? 'model_finished' : 'budget_exhausted';
      const reason = finished ? 'đã trả lời' : 'hết lượt';
      get('feedback').textContent = (get('prediction').value === expected ? 'Đúng. ' : `Chưa đúng. Agent ${reason}. `)
        + ({success: 'Cần ba lượt để tìm, đọc rồi trả lời. Đến lượt ba, Agent mới có nội dung làm bằng chứng.',
          recovery: 'Đến lượt ba, Agent mới đọc được ghi chú. Muốn trả lời, nó cần thêm một lượt.',
          loop: 'Cả ba lượt đều nhận cùng một mã. Agent vẫn chưa mở ghi chú.',
          early: 'Agent trả lời ngay ở lượt đầu nên chưa có bằng chứng từ tài liệu.'}[get('scenario').value]);
    });
    get('scenario').addEventListener('change', reset);
    get('reset').addEventListener('click', reset);
    reset();
  }

  const compact = document.querySelector('[data-practice="compaction"]');
  if (compact) {
    const packets = [...compact.querySelectorAll('[data-cost]')];
    const render = () => {
      const selected = packets.filter(input => input.checked);
      const cost = selected.reduce((sum, input) => sum + Number(input.dataset.cost), 0);
      const ids = new Set(selected.map(input => input.value));
      const problems = [];
      if (cost > 10) problems.push(`Vượt budget ${cost - 10} đơn vị.`);
      if (!ids.has('system')) problems.push('Thiếu mục tiêu và quyền chỉ đọc.');
      if (!ids.has('user')) problems.push('Thiếu yêu cầu hiện tại.');
      if (!ids.has('state')) problems.push('Thiếu ID đã xử lý và D/E còn chưa đọc.');
      if (!ids.has('evidence') && !ids.has('raw')) problems.push('Thiếu bằng chứng cho bản phân loại C.');
      compact.querySelector('[data-compact="size"]').textContent = `${cost}/10 đơn vị dung lượng minh họa`;
      compact.querySelector('meter').value = Math.min(cost, 10);
      list(compact.querySelector('[data-compact="context"]'), selected.map(input => input.dataset.text));
      compact.querySelector('[data-compact="feedback"]').textContent = problems.length
        ? problems.join(' ') : 'Đạt checklist của tình huống: còn đủ mục tiêu, yêu cầu, trạng thái và bằng chứng trong budget. Đây chưa phải kiểm chứng khả năng nhớ của model thật.';
    };
    packets.forEach(input => input.addEventListener('change', render));
    compact.querySelector('[data-compact="reset"]').addEventListener('click', () => {
      packets.forEach(input => { input.checked = ['system', 'user', 'state'].includes(input.value); }); render();
    });
    render();
  }

  const rag = document.querySelector('[data-practice="rag"]');
  if (rag) {
    const get = name => rag.querySelector(`[data-rag="${name}"]`);
    // The visible, printable source texts are the only corpus used by search/read.
    const docs = [...rag.querySelectorAll('[data-doc]')].map(node => ({
      id: node.dataset.doc, scope: node.dataset.scope,
      title: node.querySelector('summary').textContent,
      lines: [...node.querySelectorAll('li')].map(li => li.textContent)
    }));
    const tokens = text => [...new Set(text.toLowerCase().normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').match(/[a-z0-9]+/g) || [])];
    let reads = new Set();
    let searches = 0;
    const read = doc => {
      reads.add(doc.id);
      get('source-title').textContent = doc.title;
      list(get('source-lines'), doc.lines);
      get('read-status').textContent = `Đã đọc: ${[...reads].join(', ')}. Cửa sổ hiện tại: ${doc.id}, dòng 1–${doc.lines.length}.`;
      const citation = rag.querySelector(`[data-cite="${doc.id}"]`);
      citation.disabled = false;
      get('feedback').textContent = '';
    };
    get('search-form').addEventListener('submit', event => {
      event.preventDefault(); searches++;
      const query = tokens(get('query').value);
      const ranked = docs.filter(doc => !get('scope').checked || doc.scope === 'current-a')
        .map(doc => {
          const words = new Set(tokens(doc.title + ' ' + doc.lines.join(' ')));
          return {doc, score: query.filter(term => words.has(term)).length};
        }).filter(item => item.score > 0)
        .sort((a, b) => b.score - a.score || a.doc.id.localeCompare(b.doc.id))
        .slice(0, Number(get('k').value));
      get('results').replaceChildren();
      ranked.forEach(({doc, score}) => {
        const li = document.createElement('li');
        const heading = document.createElement('strong'); heading.textContent = doc.title;
        const snippet = document.createElement('p');
        const line = doc.lines.find(line => tokens(line).some(term => query.includes(term))) || doc.lines[0];
        snippet.textContent = `Khớp ${score} từ truy vấn · “${line}”`;
        const button = document.createElement('button');
        button.type = 'button'; button.className = 'button'; button.textContent = `Đọc nguồn ${doc.id}`;
        button.addEventListener('click', () => read(doc));
        li.append(heading, snippet, button); get('results').append(li);
      });
      get('search-status').textContent = `Lượt tìm ${searches}: ${ranked.length} kết quả.`
        + (ranked.length ? ' Mở nguồn và kiểm lớp/kỳ trước khi dẫn.' : ' Không khớp từ nào. Thử “milestone” hoặc “late days”.');
      get('feedback').textContent = '';
    });
    get('answer-form').addEventListener('submit', event => {
      event.preventDefault();
      const cited = [...rag.querySelectorAll('[data-cite]:checked')].map(input => input.dataset.cite);
      const valid = cited.filter(id => reads.has(id));
      const policy = get('policy').value === 'no';
      const deadline = get('deadline').value === 'thu5';
      const sourcePolicy = valid.includes('B'); const sourceDeadline = valid.includes('A');
      const wrongScope = valid.some(id => ['C', 'E'].includes(id));
      const irrelevant = valid.includes('D');
      const passed = policy && deadline && sourcePolicy && sourceDeadline && !wrongScope && !irrelevant;
      const parts = [policy ? 'Nội dung late days đúng.' : 'Late days chưa đúng: kiểm nguồn B.',
        deadline ? 'Hạn nộp đúng.' : 'Hạn nộp chưa đúng: kiểm nguồn A.',
        sourcePolicy ? 'Có dẫn B cho quy định.' : 'Thiếu nguồn B đã đọc cho quy định.',
        sourceDeadline ? 'Có dẫn A cho hạn nộp.' : 'Thiếu nguồn A đã đọc cho hạn nộp.'];
      if (wrongScope) parts.push('C/E sai lớp hoặc kỳ; bỏ khỏi trích dẫn.');
      if (irrelevant) parts.push('D nói về Final, không hỗ trợ hai nhận định này.');
      get('feedback').textContent = (passed ? 'Đạt 4/4 tiêu chí. ' : 'Chưa đạt đủ tiêu chí. ') + parts.join(' ');
    });
    rag.querySelectorAll('[data-cite], [data-rag="policy"], [data-rag="deadline"]').forEach(input => {
      input.addEventListener('change', () => { get('feedback').textContent = ''; });
    });
    get('reset').addEventListener('click', () => {
      get('search-form').reset(); get('answer-form').reset(); reads = new Set(); searches = 0;
      rag.querySelectorAll('[data-cite]').forEach(input => { input.checked = false; input.disabled = true; });
      get('results').replaceChildren(); get('source-lines').replaceChildren();
      get('source-title').textContent = 'Chưa mở nguồn';
      get('search-status').textContent = 'Nhập truy vấn rồi tìm trong năm tài liệu giả lập.';
      get('read-status').textContent = 'Chưa đọc nguồn nào.'; get('feedback').textContent = '';
    });
  }
})();
