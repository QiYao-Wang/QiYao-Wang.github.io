'use strict';
function bindDemo(id, update) {
  const figure = document.getElementById(id);
  if (!figure) return;
  const slider = figure.querySelector('input');
  function render() {
    const weight = Number(slider.value);
    figure.querySelector('output').textContent = weight.toFixed(1);
    const rows = Array.from(figure.querySelectorAll('tr')).slice(1);
    figure.querySelector('p').textContent = update(rows, weight);
  }
  slider.addEventListener('input', render);
  render();
}

bindDemo('memory', (rows, weight) => {
  const scores = rows.map(({cells}) => {
    const values = Array.from(cells, cell => Number(cell.textContent));
    const score = values[1] + values[2] + values[3] * weight;
    cells[4].textContent = score.toFixed(2);
    return score;
  });
  const winner = scores.indexOf(Math.max(...scores));
  rows.forEach((row, i) => row.classList.toggle('top', i === winner));
  return '优先检索「' + rows[winner].cells[0].textContent + '」';
});

bindDemo('effects', (rows, weight) => {
  let sum = 0;
  rows.forEach(({cells}) => {
    const actual = Number(cells[1].textContent.replace('−', '-'));
    const error = Math.abs(actual * (weight - 1));
    cells[2].textContent = (actual * weight).toFixed(1);
    cells[3].textContent = error.toFixed(1);
    sum += error;
  });
  return '相关系数 r = 1\n平均绝对误差 ' + (sum / rows.length).toFixed(2) + ' 个百分点';
});

const cells = document.getElementById('cells');
if (cells) {
  const grid = cells.querySelector('.grid');
  const [advance, reset] = cells.querySelectorAll('button');
  let state, step;
  function draw() {
    const row = document.createElement('div');
    row.textContent = 't = ' + step;
    row.setAttribute('role', 'img');
    row.setAttribute('aria-label', '第' + step + '步，' + state.map(x => x ? '黑' : '白').join(''));
    state.forEach(x => {
      const square = document.createElement('span');
      if (x) square.className = 'black';
      row.append(square);
    });
    grid.append(row);
    advance.disabled = step === 4;
  }
  function start() {
    grid.replaceChildren();
    step = 0;
    state = [0,0,0,0,1,0,0,0,0];
    draw();
  }
  advance.onclick = () => {
    state = state.map((_, i) => (state[i-1] || 0) ^ (state[i+1] || 0));
    step++;
    draw();
  };
  reset.onclick = start;
  start();
}
