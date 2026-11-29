/* Ideal amplitude-invariant Clarke/Park teaching model; no hardware control. */
document.addEventListener('DOMContentLoaded', () => {
  'use strict';
  const lab = document.getElementById('field-lab');
  if (!lab) return;
  const get = id => document.getElementById(id);
  const angle = get('rotor-angle');
  const peak = get('peak-current');
  const format = value => (Math.abs(value) < 0.0005 ? 0 : value).toFixed(3);
  const point = (theta, radius) => [230 + radius * Math.cos(theta), 170 - radius * Math.sin(theta)];
  const update = () => {
    const deg = Number(angle.value);
    const theta = deg * Math.PI / 180;
    const I = Number(peak.value);
    const phi = theta + Math.PI / 2;
    const ia = I * Math.cos(phi);
    const ib = I * Math.cos(phi - 2 * Math.PI / 3);
    const ic = I * Math.cos(phi + 2 * Math.PI / 3);
    const alpha = ia;
    const beta = (ia + 2 * ib) / Math.sqrt(3);
    const id = alpha * Math.cos(theta) + beta * Math.sin(theta);
    const iq = -alpha * Math.sin(theta) + beta * Math.cos(theta);
    for (const [key, value] of Object.entries({ia, ib, ic, id, iq, sum: ia + ib + ic})) {
      get(`${key}-value`).textContent = format(value);
    }
    get('angle-value').textContent = `${deg}°`;
    get('current-value').textContent = `${I.toFixed(1)} A`;
    angle.setAttribute('aria-valuetext', `${deg} 度电角度`);
    peak.setAttribute('aria-valuetext', `${I.toFixed(1)} 安培`);
    const summary = `电角度 ${deg}°，电流峰值 ${I.toFixed(1)} A；i_d = ${format(id)} A，i_q = ${format(iq)} A。`;
    get('lab-status').textContent = summary;
    get('field-desc').textContent = `${summary}橙色实线为 d 轴，灰色虚线为 q 轴，蓝色实线为电流矢量。`;
    for (const [name, t, r] of [['d-axis', theta, 120], ['q-axis', phi, 120], ['current-vector', phi, 24 * I]]) {
      const [x, y] = point(t, r);
      get(name).setAttribute('x2', x);
      get(name).setAttribute('y2', y);
    }
    get('current-vector').style.display = I === 0 ? 'none' : '';
    for (const [name, t] of [['d-label', theta], ['q-label', phi]]) {
      const [x, y] = point(t, 140);
      get(name).setAttribute('x', x);
      get(name).setAttribute('y', y + 5);
    }
  };
  angle.addEventListener('input', update);
  peak.addEventListener('input', update);
  get('lab-reset').addEventListener('click', () => {
    angle.value = '0';
    peak.value = '1';
    update();
  });
  update();
  lab.hidden = false;
});
