'use strict';

// Classroom variant of Schelling's checkerboard. Each step moves one resident.
const Schelling = (() => {
  const width = 16, height = 13, size = width * height;
  const cells = Array.from({length: size}, (_, i) => i);
  const x = i => i % width, y = i => Math.floor(i / width);
  const distance = (i, j) => Math.abs(x(i)-x(j)) + Math.abs(y(i)-y(j));
  const neighbors = cells.map(i => cells.filter(j => i !== j &&
    Math.max(Math.abs(x(i)-x(j)), Math.abs(y(i)-y(j))) === 1));
  const radius = i => (2*x(i)-width+1)**2 + (2*y(i)-height+1)**2;
  const central = cells.slice().sort((i,j) => radius(i)-radius(j) || i-j);
  const limit = 300;

  function layout(seed, holes) {
    const board = cells.map(i => i < holes ? 0 : 1 + i % 2);
    let state = seed;
    for (let i = size - 1; i > 0; i--) {
      state = (Math.imul(1664525, state) + 1013904223) >>> 0;
      const j = Math.floor(state / 4294967296 * (i+1));
      [board[i],board[j]] = [board[j],board[i]];
    }
    return board;
  }

  function inspect(board, threshold, order) {
    const empty = [], unhappy = new Set();
    let same = 0, total = 0, isolated = 0, sum = 0;
    const counts = neighbors.map((near,i) => {
      const count = [0,0,0];
      for (const j of near) count[board[j]]++;
      const n = count[1]+count[2], group = board[i];
      if (!group) empty.push(i);
      else if (!n) isolated++;
      else {
        same += count[group];
        total += n;
        sum += count[group]/n;
        if (100*count[group] < threshold*n) unhappy.add(i);
      }
      return count;
    });
    const stats = {same:same/2, total:total/2, isolated, unhappy,
      average:sum/(size-empty.length-isolated)};
    for (const from of order === 'center' ? central : cells) {
      if (!unhappy.has(from)) continue;
      let best = null;
      const group = board[from];
      for (const to of empty) {
        const d = distance(from,to);
        if (best && d >= best.distance) continue;
        // The old home is empty when evaluating the new neighborhood.
        const remove = neighbors[to].includes(from) ? 1 : 0;
        const good = counts[to][group]-remove;
        const n = counts[to][1]+counts[to][2]-remove;
        if (n && 100*good >= threshold*n) {
          best = {from,to,group,distance:d,good,n,
            oldGood:counts[from][group],oldN:counts[from][1]+counts[from][2]};
        }
      }
      if (best) return {...stats,move:best};
    }
    return {...stats,move:null};
  }

  function run(seed, holes, threshold, order) {
    const board = layout(seed,holes);
    const history = [];
    for (let i = 0; i <= limit; i++) {
      const stats = inspect(board,threshold,order);
      history.push({...stats,board:board.slice()});
      const m = stats.move;
      if (!m || i === limit) break;
      board[m.to] = m.group;
      board[m.from] = 0;
    }
    return history;
  }
  return {run,width,height,limit};
})();

(() => {
  const town = document.querySelector('#town');
  const find = selector => town.querySelector(selector);
  const threshold = find('#tolerance'), holes = find('#vacancies');
  const order = find('#schedule'), seed = find('#town-seed');
  const time = find('#town-time'), board = find('.board');
  const advance = find('#advance-town'), finish = find('#finish-town');
  const rewind = find('#rewind-town');
  const pct = v => Number.isFinite(v) ? (100*v).toFixed(1)+'%' : '无定义';
  const coords = i => '（'+(1+Math.floor(i/Schelling.width))+'，'+(1+i%Schelling.width)+'）';
  let history;
  for (let i=1; i<=30; i++) seed.add(new Option(String(i),String(i)));
  const tiles = Array.from({length:Schelling.width*Schelling.height}, () =>
    board.appendChild(document.createElement('span')));

  function render() {
    const state = history[+time.value], m = state.move;
    tiles.forEach((tile,i) => {
      tile.className = 'group'+state.board[i]+(i===m?.from?' origin':i===m?.to?' target':'');
    });
    const atEnd = time.value === time.max;
    advance.disabled = finish.disabled = atEnd;
    rewind.disabled = +time.value === 0;
    time.disabled = history.length === 1;
    find('output[for=town-time]').value = time.value+' / '+time.max;
    find('#edge-share').textContent = pct(state.same/state.total);
    find('#person-share').textContent = pct(state.average);
    find('#dissatisfied').textContent = state.unhappy.size+' 人';
    find('#isolated').textContent = state.isolated+' 人';
    const people = (tiles.length-Number(holes.value))/2;
    find('#town-count').textContent = '两类各 '+people+' 人，同类边 '+state.same+' / '+state.total+'。';
    let status;
    if (m && atEnd) status = '已达迁移上限，仍有可行迁移，不能判定终局。';
    else if (m) status = '下一步，'+(m.group===1?'A':'B')+' 类居民从'+coords(m.from)+'迁往'+coords(m.to)+'，同类邻居比例从 '+m.oldGood+'/'+m.oldN+' 变为 '+m.good+'/'+m.n+'。';
    else if (state.unhappy.size) status = '停滞。仍有人不满意，但没有人能找到合格空位。';
    else status = '迁移结束。所有有邻居的居民均达到阈值。';
    find('#town-state').textContent = status;
    board.setAttribute('aria-label','13 行 16 列的居民地图，第 '+time.value+' 步。'+status);
  }

  function reset() {
    history = Schelling.run(+seed.value,+holes.value,+threshold.value,order.value);
    time.max = history.length-1;
    time.value = 0;
    find('output[for=tolerance]').value = threshold.value+'%';
    render();
  }
  threshold.oninput = reset;
  order.onchange = holes.onchange = seed.onchange = reset;
  time.oninput = render;
  advance.onclick = () => {time.value = +time.value+1; render();};
  finish.onclick = () => {time.value = time.max; render();};
  rewind.onclick = () => {time.value = 0; render();};
  find('#default-town').onclick = () => {
    threshold.value = 50;
    holes.value = 70;
    order.value = 'row';
    seed.value = 1;
    reset();
  };
  reset();
})();
