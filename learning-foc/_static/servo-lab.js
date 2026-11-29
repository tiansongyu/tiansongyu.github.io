/* Teaching model of a q-axis current loop and a rigid reduction gear. */
(() => {
  'use strict';

  const step = 0.0005;
  const duration = 3;
  const loadTime = 1.2;
  const ratio = 6;
  const torqueConstant = 0.12;
  const backEmfConstant = 0.08;
  const resistance = 0.4;
  const inductance = 0.002;
  const inertia = 0.003;
  const viscousFriction = 0.005;
  const degreesPerRadian = 180 / Math.PI;
  const rpmPerRadianPerSecond = 60 / (2 * Math.PI);

  function format(value) {
    return (Math.abs(value) < 0.005 ? 0 : value).toFixed(2);
  }

  function clamp(value, limit) {
    return Math.max(-limit, Math.min(limit, value));
  }

  function makePI(proportionalGain, integralGain, limit) {
    let integral = 0;
    return error => {
      const requested = proportionalGain * error + integral;
      const limited = clamp(requested, limit);
      if (limited === requested || (requested - limited) * error < 0) {
        integral += integralGain * error * step;
      }
      return limited;
    };
  }

  function simulate(targetAngle, loadTorque) {
    const samples = [];
    let position = 0;
    let speed = 0;
    let current = 0;
    const speedPI = makePI(0.9, 12, 8);
    const currentPI = makePI(1, 200, 10);
    const targetRadians = targetAngle / degreesPerRadian;
    const steps = Math.round(duration / step);

    for (let index = 0; index <= steps; index++) {
      const time = index * step;
      const speedTarget = clamp(ratio * 6 * (targetRadians - position), 14);
      const currentTarget = speedPI(speedTarget - speed);
      const voltage = currentPI(currentTarget - current);
      const motorLoad = time >= loadTime ? loadTorque / ratio : 0;

      if (index % 8 === 0) {
        samples.push({
          time,
          position: [targetAngle, position * degreesPerRadian],
          speed: [speedTarget * rpmPerRadianPerSecond, speed * rpmPerRadianPerSecond],
          current: [currentTarget, current],
        });
      }

      const currentRate = (voltage - resistance * current - backEmfConstant * speed) / inductance;
      const acceleration = (torqueConstant * current - viscousFriction * speed - motorLoad) / inertia;
      position += speed * step / ratio;
      speed += acceleration * step;
      current += currentRate * step;
    }
    return samples;
  }

  const charts = {
    position: { range: [-10, 60], ticks: [0, 30, 60] },
    speed: { range: [-60, 150], ticks: [-60, 0, 75, 150] },
    current: { range: [-10, 10], ticks: [-10, -5, 0, 5, 10] },
  };

  function drawChart(canvas, samples, loadTorque) {
    const { width, height } = canvas.getBoundingClientRect();
    if (!width || !height) return;

    const scale = window.devicePixelRatio || 1;
    canvas.width = Math.round(width * scale);
    canvas.height = Math.round(height * scale);
    const context = canvas.getContext('2d');
    context.scale(scale, scale);
    context.font = '12px system-ui, sans-serif';

    const { signal } = canvas.dataset;
    const { range: [min, max], ticks } = charts[signal];
    const left = 36;
    const right = width - 25;
    const top = 10;
    const bottom = height - 26;
    const x = time => left + time / duration * (right - left);
    const y = value => bottom - (value - min) / (max - min) * (bottom - top);

    function line(x1, y1, x2, y2, color, dash = []) {
      context.strokeStyle = color;
      context.lineWidth = 1;
      context.setLineDash(dash);
      context.beginPath();
      context.moveTo(x1, y1);
      context.lineTo(x2, y2);
      context.stroke();
    }

    context.fillStyle = '#4b5655';
    context.textAlign = 'right';
    context.textBaseline = 'middle';
    for (const tick of ticks) {
      line(left, y(tick), right, y(tick), tick === 0 ? '#9b9588' : '#d9d2c3');
      context.fillText(String(tick), left - 8, y(tick));
    }

    context.textAlign = 'center';
    for (const time of [0, 1, 2, 3]) {
      context.fillText(`${time} s`, x(time), height - 12);
    }
    if (loadTorque > 0) {
      line(x(loadTime), top, x(loadTime), bottom, '#626d69', [2, 4]);
    }

    context.save();
    context.beginPath();
    context.rect(left, top - 2, right - left, bottom - top + 4);
    context.clip();

    for (const [series, color, dash] of [[1, '#23577e', []], [0, '#903c22', [6, 4]]]) {
      context.strokeStyle = color;
      context.setLineDash(dash);
      context.lineWidth = 2;
      context.beginPath();
      const [first, ...remaining] = samples;
      context.moveTo(x(first.time), y(first[signal][series]));
      for (const sample of remaining) {
        context.lineTo(x(sample.time), y(sample[signal][series]));
      }
      context.stroke();
    }
    context.restore();
  }

  document.addEventListener('DOMContentLoaded', () => {
    const lab = document.getElementById('servo-lab');
    if (!lab) return;

    const target = document.getElementById('servo-target');
    const load = document.getElementById('servo-load');
    const targetValue = document.getElementById('servo-target-value');
    const loadValue = document.getElementById('servo-load-value');
    const state = document.getElementById('servo-state');
    const canvases = lab.querySelectorAll('canvas');
    let samples;
    let loadTorque;

    function draw() {
      for (const canvas of canvases) drawChart(canvas, samples, loadTorque);
    }

    function update() {
      const targetAngle = Number(target.value);
      loadTorque = Number(load.value);
      targetValue.textContent = `${targetAngle}°`;
      loadValue.textContent = `${loadTorque.toFixed(1)} N·m`;
      target.setAttribute('aria-valuetext', `${targetAngle} 度`);
      load.setAttribute('aria-valuetext', `${loadTorque.toFixed(1)} 牛米`);

      samples = simulate(targetAngle, loadTorque);
      const end = samples.at(-1);
      const loadedError = Math.max(...samples
        .filter(sample => sample.time >= loadTime)
        .map(sample => Math.abs(targetAngle - sample.position[1])));
      const finalState = `3 s 时，输出轴角度 ${format(end.position[1])}°，`
        + `电机轴转速 ${format(end.speed[1])} rpm，保持电流 ${format(end.current[1])} A。`;
      state.textContent = loadTorque > 0
        ? `${finalState} 加载后的最大位置误差为 ${format(loadedError)}°。`
        : finalState;
      draw();
    }

    target.addEventListener('input', update);
    load.addEventListener('input', update);
    document.getElementById('servo-reset').addEventListener('click', () => {
      target.value = target.defaultValue;
      load.value = load.defaultValue;
      update();
    });
    lab.hidden = false;
    update();
    const observer = new ResizeObserver(draw);
    observer.observe(lab.querySelector('.servo-charts'));
  });
})();
