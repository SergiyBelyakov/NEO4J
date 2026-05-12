const blocks = [];
const blockList = document.getElementById('blocks');
const queryEl = document.getElementById('query');
const hintsEl = document.getElementById('hints');

function renderBlocks() {
  blockList.innerHTML = '';
  blocks.forEach((b, idx) => {
    const li = document.createElement('li');
    li.textContent = `${b.kind}: ${b.text}`;
    const del = document.createElement('button');
    del.textContent = 'x';
    del.onclick = () => {
      blocks.splice(idx, 1);
      updateQuery();
    };
    li.appendChild(del);
    blockList.appendChild(li);
  });
}

async function updateQuery() {
  renderBlocks();
  const res = await fetch('/api/generate', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({blocks})
  });
  const data = await res.json();
  queryEl.textContent = data.query || '';
  hintsEl.innerHTML = '';
  (data.hints || []).forEach((hint) => {
    const li = document.createElement('li');
    li.textContent = hint;
    hintsEl.appendChild(li);
  });
}

document.querySelectorAll('.palette').forEach(btn => {
  btn.addEventListener('click', () => {
    blocks.push({kind: btn.dataset.kind, text: btn.dataset.text});
    updateQuery();
  });
});

document.querySelectorAll('.template').forEach(btn => {
  btn.addEventListener('click', () => {
    const tpl = JSON.parse(btn.dataset.template);
    blocks.splice(0, blocks.length, ...tpl.blocks);
    updateQuery();
  });
});

document.getElementById('clear').addEventListener('click', () => {
  blocks.splice(0, blocks.length);
  updateQuery();
});

updateQuery();
