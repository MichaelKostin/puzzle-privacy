(() => {
  'use strict';
  const root = document.querySelector('[data-puzzle]');
  if (!root) return;
  const t = JSON.parse(document.getElementById('game-strings').textContent);
  const board = root.querySelector('.board');
  const tray = root.querySelector('.tray');
  const status = root.querySelector('[role=status]');
  const progress = root.querySelector('progress');
  const count = root.querySelector('.count');
  const win = root.querySelector('.completion');
  let selected = null, placed = new Set(), drag = null;
  const pieces = [], slots = [];
  const say = text => { status.textContent = text; };
  function choose(id) {
    selected = selected === id ? null : id;
    pieces.forEach((p, i) => p.setAttribute('aria-pressed', String(i === selected)));
    if (selected !== null) say(t.selected.replace('{n}', selected + 1));
  }
  function place(id) {
    if (placed.has(id)) return;
    placed.add(id);
    pieces[id].hidden = true;
    slots[id].classList.add('filled');
    slots[id].disabled = true;
    slots[id].setAttribute('aria-label', t.placed.replace('{n}', id + 1));
    selected = null;
    pieces.forEach(p => p.setAttribute('aria-pressed', 'false'));
    progress.value = placed.size;
    count.textContent = `${placed.size} / 16`;
    say(t.progress.replace('{n}', placed.size));
    if (placed.size === 16) {
      win.hidden = false;
      board.classList.add('complete');
      say(t.done);
      root.querySelector('.replay').focus({ preventScroll: true });
    } else {
      pieces.find(p => !p.hidden).focus({ preventScroll: true });
    }
  }
  function reset() {
    cancelDrag();
    placed = new Set(); selected = null;
    const order = Array.from({ length: 16 }, (_, i) => i);
    for (let i = 15; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [order[i], order[j]] = [order[j], order[i]];
    }
    order.forEach(id => { const p = pieces[id]; p.hidden = false; p.setAttribute('aria-pressed', 'false'); tray.append(p); });
    slots.forEach((s, id) => { s.disabled = false; s.classList.remove('filled'); s.setAttribute('aria-label', t.slot.replace('{n}', id + 1)); });
    progress.value = 0; count.textContent = '0 / 16';
    win.hidden = true; board.classList.remove('complete'); say(t.instructions);
  }
  function cancelDrag() {
    if (!drag) return;
    drag.ghost?.remove();
    drag.source.classList.remove('dragging');
    drag = null;
  }
  function position(ghost, x, y, size) {
    ghost.style.left = `${x - size / 2}px`; ghost.style.top = `${y - size / 2}px`;
  }
  for (let id = 0; id < 16; id++) {
    const x = (id % 4) * 100 / 3, y = Math.floor(id / 4) * 100 / 3;
    const slot = document.createElement('button');
    slot.type = 'button'; slot.className = 'slot'; slot.style.backgroundPosition = `${x}% ${y}%`;
    slot.addEventListener('click', () => {
      if (selected === null) { say(t.instructions); return; }
      if (selected === id) place(id); else say(t.retry);
    });
    slots.push(slot); board.append(slot);
    const piece = document.createElement('button');
    piece.type = 'button'; piece.className = 'piece'; piece.style.backgroundPosition = `${x}% ${y}%`;
    piece.setAttribute('aria-label', t.piece.replace('{n}', id + 1));
    let suppressClick = false;
    piece.addEventListener('click', () => { if (suppressClick) { suppressClick = false; return; } choose(id); });
    piece.addEventListener('pointerdown', e => {
      if (e.button !== 0 || drag) return;
      suppressClick = false;
      piece.setPointerCapture(e.pointerId);
      drag = { id, pointer: e.pointerId, source: piece, x: e.clientX, y: e.clientY, ghost: null };
    });
    piece.addEventListener('pointermove', e => {
      if (!drag || drag.pointer !== e.pointerId) return;
      if (!drag.ghost && Math.hypot(e.clientX - drag.x, e.clientY - drag.y) < 8) return;
      if (!drag.ghost) {
        drag.size = slots[id].getBoundingClientRect().width;
        drag.ghost = piece.cloneNode(false);
        drag.ghost.removeAttribute('aria-pressed'); drag.ghost.setAttribute('aria-hidden', 'true'); drag.ghost.tabIndex = -1;
        drag.ghost.className = 'piece drag-ghost';
        drag.ghost.style.width = `${drag.size}px`; drag.ghost.style.height = `${drag.size}px`;
        document.body.append(drag.ghost); piece.classList.add('dragging');
      }
      position(drag.ghost, e.clientX, e.clientY, drag.size);
    });
    piece.addEventListener('pointerup', e => {
      if (!drag || drag.pointer !== e.pointerId) return;
      if (drag.ghost) {
        suppressClick = true;
        const target = slots[id].getBoundingClientRect(), size = drag.size;
        const left = e.clientX - size / 2, top = e.clientY - size / 2;
        const w = Math.max(0, Math.min(left + size, target.right) - Math.max(left, target.left));
        const h = Math.max(0, Math.min(top + size, target.bottom) - Math.max(top, target.top));
        if (w * h / (size * size) >= .5) place(id); else say(t.retry);
      }
      cancelDrag();
    });
    piece.addEventListener('pointercancel', cancelDrag);
    piece.addEventListener('lostpointercapture', cancelDrag);
    pieces.push(piece);
  }
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { cancelDrag(); selected = null; pieces.forEach(p => p.setAttribute('aria-pressed', 'false')); } });
  window.addEventListener('resize', cancelDrag);
  window.addEventListener('blur', cancelDrag);
  root.querySelector('.replay').addEventListener('click', reset);
  const image = new Image();
  image.onload = () => { reset(); root.querySelector('.game-ui').hidden = false; root.querySelector('.fallback').hidden = true; };
  image.src = root.dataset.image;
})();
