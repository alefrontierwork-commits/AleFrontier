"use strict";

const canvas = document.querySelector("#game");
const context = canvas.getContext("2d");
const familyButtons = [...document.querySelectorAll(".family")];
const startButton = document.querySelector("#start-button");
const interveneButton = document.querySelector("#intervene-button");
const rewardPanel = document.querySelector("#reward-panel");
const rewardOptions = document.querySelector("#reward-options");

const families = {
  blade: { label: "광역 참격", color: "#e76f51", effect: "가장 위험한 길의 몬스터에게 큰 피해" },
  guard: { label: "수호 보호막", color: "#6ca6e8", effect: "수호탑 피해를 잠시 막음" },
  engineer: { label: "포탑 과충전", color: "#e9c46a", effect: "포탑 공격 속도를 잠시 높임" }
};

const rewards = [
  { title: "정령 조각 +30", apply: state => { state.shards += 30; } },
  { title: "수호탑 수리 +20%", apply: state => { state.tower = Math.min(100, state.tower + 20); } },
  { title: "포탑 강화", apply: state => { state.turretLevel += 1; } }
];

const state = {
  running: false,
  family: "blade",
  wave: 1,
  timeLeft: 60,
  tower: 100,
  shards: 0,
  turretLevel: 1,
  cooldown: 0,
  shield: 0,
  overcharge: 0,
  monsters: [],
  spawnClock: 0,
  attackClock: 0,
  lastFrame: 0
};

function resetWave() {
  state.timeLeft = 60;
  state.monsters = [];
  state.spawnClock = 0;
  state.attackClock = 0;
  state.cooldown = 0;
  state.shield = 0;
  state.overcharge = 0;
}

function updateHud() {
  document.querySelector("#wave-label").textContent = `웨이브 ${state.wave}`;
  document.querySelector("#timer-label").textContent = `${Math.ceil(state.timeLeft)}초`;
  document.querySelector("#tower-label").textContent = `탑 ${Math.round(state.tower)}%`;
  document.querySelector("#shard-label").textContent = `정령 조각 ${state.shards}`;
  const family = families[state.family];
  interveneButton.textContent = `개입: ${family.label}`;
  interveneButton.disabled = !state.running || state.cooldown > 0;
  document.querySelector("#cooldown-label").textContent = state.cooldown > 0
    ? `개입 재사용 대기시간 ${state.cooldown.toFixed(1)}초`
    : state.running ? `현재 효과: ${family.effect}` : "자동 방어를 관전하세요. 위기 때 한 번만 누르세요.";
}

function spawnMonster() {
  const lanes = [125, 240, 355];
  state.monsters.push({
    lane: lanes[Math.floor(Math.random() * lanes.length)],
    x: 860,
    hp: 14 + state.wave * 3,
    speed: 14 + state.wave * 1.4
  });
}

function autoDefense(delta) {
  state.attackClock += delta;
  const cadence = state.overcharge > 0 ? 0.24 : 0.65;
  if (state.attackClock < cadence || state.monsters.length === 0) return;
  state.attackClock = 0;
  const target = [...state.monsters].sort((a, b) => a.x - b.x)[0];
  target.hp -= 6 * state.turretLevel;
}

function resolveDefeats() {
  state.monsters = state.monsters.filter(monster => {
    if (monster.hp > 0) return true;
    state.shards += 2;
    return false;
  });
}

function endWave() {
  state.running = false;
  state.shards += 10 + state.wave * 2;
  document.querySelector("#status").textContent = `웨이브 ${state.wave} 방어 성공. 정령 조각을 정산했습니다.`;
  if (state.wave % 5 === 0) showRewards();
  else nextWave();
  updateHud();
}

function nextWave() {
  state.wave += 1;
  resetWave();
  state.running = true;
  document.querySelector("#status").textContent = `웨이브 ${state.wave} 자동 방어 중. 위기 때 개입 버튼을 사용하세요.`;
  updateHud();
}

function showRewards() {
  rewardOptions.innerHTML = "";
  rewardPanel.classList.remove("hidden");
  rewards.forEach(reward => {
    const button = document.createElement("button");
    button.className = "reward-option";
    button.textContent = reward.title;
    button.addEventListener("click", () => {
      reward.apply(state);
      rewardPanel.classList.add("hidden");
      nextWave();
    }, { once: true });
    rewardOptions.append(button);
  });
}

function intervene() {
  if (!state.running || state.cooldown > 0) return;
  const family = families[state.family];
  state.cooldown = 5;
  if (state.family === "blade") {
    const dangerLane = state.monsters.sort((a, b) => a.x - b.x)[0]?.lane;
    state.monsters.forEach(monster => { if (monster.lane === dangerLane) monster.hp -= 30; });
  } else if (state.family === "guard") {
    state.shield = 4;
  } else {
    state.overcharge = 5;
  }
  document.querySelector("#status").textContent = `${family.label} 발동: ${family.effect}.`;
  resolveDefeats();
  updateHud();
}

function step(timestamp) {
  if (!state.lastFrame) state.lastFrame = timestamp;
  const delta = Math.min((timestamp - state.lastFrame) / 1000, 0.1);
  state.lastFrame = timestamp;
  if (state.running) {
    state.timeLeft -= delta;
    state.spawnClock += delta;
    state.cooldown = Math.max(0, state.cooldown - delta);
    state.shield = Math.max(0, state.shield - delta);
    state.overcharge = Math.max(0, state.overcharge - delta);
    if (state.spawnClock > Math.max(0.55, 1.35 - state.wave * 0.04)) {
      spawnMonster();
      state.spawnClock = 0;
    }
    state.monsters.forEach(monster => { monster.x -= monster.speed * delta; });
    const escaped = state.monsters.filter(monster => monster.x < 145);
    if (escaped.length) {
      state.tower -= state.shield > 0 ? 0 : escaped.length * 5;
      state.monsters = state.monsters.filter(monster => monster.x >= 145);
    }
    autoDefense(delta);
    resolveDefeats();
    if (state.tower <= 0) {
      state.tower = 0;
      state.running = false;
      document.querySelector("#status").textContent = "수호탑이 무너졌습니다. 방어 시작으로 다시 도전하세요.";
    } else if (state.timeLeft <= 0) {
      endWave();
    }
    updateHud();
  }
  draw();
  requestAnimationFrame(step);
}

function draw() {
  context.clearRect(0, 0, canvas.width, canvas.height);
  context.fillStyle = "#13233a";
  context.fillRect(0, 0, canvas.width, canvas.height);
  [125, 240, 355].forEach((lane, index) => {
    context.strokeStyle = "#2f5071";
    context.lineWidth = 22;
    context.beginPath();
    context.moveTo(870, lane);
    context.lineTo(185, lane);
    context.stroke();
    context.fillStyle = "#a9c6e8";
    context.font = "14px Segoe UI";
    context.fillText(["북쪽 길", "중앙 길", "남쪽 길"][index], 720, lane - 18);
  });
  context.fillStyle = state.shield > 0 ? "#7bdff2" : "#7965b8";
  context.fillRect(85, 155, 100, 170);
  context.fillStyle = "#eef4ff";
  context.font = "bold 18px Segoe UI";
  context.fillText("수호탑", 105, 245);
  context.fillStyle = families[state.family].color;
  context.beginPath();
  context.arc(230, 240, 18, 0, Math.PI * 2);
  context.fill();
  context.fillStyle = "#eef4ff";
  context.font = "13px Segoe UI";
  context.fillText("모험가", 205, 275);
  state.monsters.forEach(monster => {
    context.fillStyle = "#e76f51";
    context.beginPath();
    context.arc(monster.x, monster.lane, 12, 0, Math.PI * 2);
    context.fill();
    context.fillStyle = "#f8d5ce";
    context.fillRect(monster.x - 13, monster.lane - 22, Math.max(0, Math.min(26, monster.hp)), 4);
  });
  context.fillStyle = "#e9c46a";
  context.fillRect(290, 205, 18, 18);
  context.fillRect(290, 320, 18, 18);
}

familyButtons.forEach(button => button.addEventListener("click", () => {
  if (state.running) return;
  state.family = button.dataset.family;
  familyButtons.forEach(item => item.classList.toggle("selected", item === button));
  updateHud();
}));

startButton.addEventListener("click", () => {
  state.running = true;
  state.wave = 1;
  state.tower = 100;
  state.shards = 0;
  state.turretLevel = 1;
  resetWave();
  rewardPanel.classList.add("hidden");
  document.querySelector("#status").textContent = "웨이브 1 자동 방어 중. 위기 때 개입 버튼을 사용하세요.";
  updateHud();
});
interveneButton.addEventListener("click", intervene);
updateHud();
requestAnimationFrame(step);
