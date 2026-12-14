// Purchase-request demonstration. Fictional data only, kept in memory, nothing stored or sent. Text is set with textContent.
(() => {
  const $ = id => document.getElementById(id);
  let n = 3, tick = 0;
  const reqs = [
    { id: 1, item: 'Standing desk (sample)', amt: 18000, why: 'Fictional example.', by: 'Asha', status: 'pending', note: '' },
    { id: 2, item: 'Label printer (sample)', amt: 6500, why: 'Fictional example.', by: 'Asha', status: 'approved', note: '' }
  ];
  const log = [];
  const stamp = () => 'Step ' + (++tick);
  const add = t => { log.unshift(stamp() + ': ' + t); draw(); };
  const role = () => $('role').value;
  const who = () => role() === 'approver' ? 'Ravi' : 'Asha';
  const el = (tag, text, cls) => { const e = document.createElement(tag); if (text !== undefined) e.textContent = text; if (cls) e.className = cls; return e; };
  const money = v => 'INR ' + v.toLocaleString('en-IN');
  const clean = v => v.replace(/\s+/g, ' ').trim();

  function notify(r, what) {
    if ($('fail').checked) { r.note = 'Notification failed. Follow up manually.'; add('Notification to ' + r.by + ' about request ' + r.id + ' (' + what + ') failed.'); }
    else add('Notified ' + r.by + ' that request ' + r.id + ' was ' + what + '.');
  }
  function act(r, kind) {
    if (role() !== 'approver') { $('qmsg').textContent = 'Only the approver can do that. Switch role to try it.'; add('Blocked: ' + who() + ' tried to ' + kind + ' request ' + r.id + ' without permission.'); return; }
    if (r.status !== 'pending') return;
    if (kind === 'reject') {
      const reason = clean($('rej').value);
      if (!reason) { $('qmsg').textContent = 'Type a reason in the box above the table to reject a request.'; return; }
      r.status = 'rejected'; r.rejectReason = reason; $('rej').value = ''; add('Ravi rejected request ' + r.id + ': ' + reason); notify(r, 'rejected');
    } else { r.status = 'approved'; add('Ravi approved request ' + r.id + '.'); notify(r, 'approved'); }
    $('qmsg').textContent = '';
  }

  function draw() {
    const rows = $('rows'); rows.replaceChildren();
    reqs.forEach(r => {
      const tr = el('tr');
      tr.append(el('td', r.item), el('td', money(r.amt)));
      const st = el('td'); st.append(el('span', r.status, 'pill ' + (r.status === 'approved' ? 'app' : r.status === 'rejected' ? 'rej' : '')));
      if (r.note) { st.append(el('div', r.note, 'err')); }
      tr.append(st);
      const ac = el('td');
      if (r.status === 'pending') {
        const a = el('button', 'Approve', 'btn small'); a.type = 'button'; a.onclick = () => act(r, 'approve');
        const x = el('button', 'Reject', 'btn small ghost'); x.type = 'button'; x.onclick = () => act(r, 'reject');
        ac.append(a, document.createTextNode(' '), x);
      }
      if (r.note) { const m = el('button', 'Mark followed up', 'btn small ghost'); m.type = 'button'; m.onclick = () => { r.note = ''; add('Manual follow-up recorded for request ' + r.id + '.'); }; ac.append(m); }
      tr.append(ac); rows.append(tr);
    });
    const l = $('log'); l.replaceChildren(); log.forEach(t => l.append(el('li', t)));
  }
  $('f').addEventListener('submit', e => {
    e.preventDefault();
    ['item', 'amt', 'why'].forEach(k => $('e-' + k).textContent = '');
    $('msg').textContent = ''; $('msg').className = 'status';
    const item = clean($('item').value), amtRaw = $('amt').value.trim(), why = clean($('why').value);
    let bad = false;
    if (!item) { $('e-item').textContent = 'Enter the item.'; bad = true; }
    if (!/^\d{1,7}$/.test(amtRaw) || Number(amtRaw) < 1) { $('e-amt').textContent = 'Enter a whole number above zero.'; bad = true; }
    if (!why) { $('e-why').textContent = 'Give a reason.'; bad = true; }
    if (bad) { $('msg').textContent = 'Please fix the highlighted fields. Your text is kept.'; return; }
    if (role() !== 'requester') { $('msg').textContent = 'Switch to the requester role to submit.'; return; }
    const amt = Number(amtRaw);
    if (reqs.some(r => r.status === 'pending' && r.by === 'Asha' && r.item.toLowerCase() === item.toLowerCase() && r.amt === amt)) { $('msg').textContent = 'This looks like a duplicate of a pending request, so it was not added again.'; add('Duplicate submission blocked for "' + item + '".'); return; }
    const r = { id: n++, item, amt, why, by: 'Asha', status: 'pending', note: '' };
    reqs.push(r); add('Asha submitted request ' + r.id + ' (' + item + ').');
    $('msg').textContent = 'Request ' + r.id + ' received and waiting for review.'; $('msg').className = 'status ok';
    $('item').value = ''; $('amt').value = ''; $('why').value = '';
  });
  $('export').addEventListener('click', () => {
    const safe = v => { let s = String(v).replace(/"/g, '""'); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; return '"' + s + '"'; };
    const csv = ['id,item,amount_inr,status,requested_by,reason'].concat(reqs.map(r => [r.id, safe(r.item), r.amt, r.status, r.by, safe(r.rejectReason || r.why)].join(','))).join('\r\n');
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv' })); a.download = 'fictional-purchase-requests.csv';
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    add('Exported ' + reqs.length + ' fictional records.');
  });
  $('role').addEventListener('change', () => { $('qmsg').textContent = ''; $('msg').textContent = ''; });
  add('Demonstration started with sample records.');
})();
