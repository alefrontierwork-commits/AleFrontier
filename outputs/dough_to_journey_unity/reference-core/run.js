"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.STAGE_HEAL_RATIO = exports.START_POTIONS = exports.PICKS_PER_STOP = exports.REWARD_SCHEDULES = exports.REWARD_CHOICES = exports.FINAL_STAGE = void 0;
exports.rollSchedule = rollSchedule;
exports.stagesToNextReward = stagesToNextReward;
exports.healAfterStage = healAfterStage;
exports.refillMp = refillMp;
exports.maxMp = maxMp;
exports.slotsOf = slotsOf;
exports.canAddTopping = canAddTopping;
exports.addTopping = addTopping;
exports.bake = bake;
exports.drawEncounter = drawEncounter;
exports.createRun = createRun;
const dice_1 = require("./dice");
const enemy_1 = require("./enemy");
const pizza_1 = require("./pizza");
const topping_1 = require("./topping");
const divide_1 = require("./divide");
const forming_1 = require("./forming");
exports.FINAL_STAGE = 10;
/** 보상 선택지는 항상 3개다. 주사위도 이 수를 바꾸지 않는다. */
exports.REWARD_CHOICES = 3;
/**
 * 보상이 나오는 라운드 조합. 판이 시작될 때 하나를 랜덤으로 뽑는다.
 * 매 판 같은 자리에서 나오면 순서를 외워 최적해를 굳힐 수 있다.
 */
exports.REWARD_SCHEDULES = [
    [1, 3, 9],
    [2, 4, 8],
];
/** 한 지점에서 고르는 카드 수. 1장을 고르면 바로 다음 라운드로 넘어간다. */
exports.PICKS_PER_STOP = 1;
function rollSchedule() {
    return exports.REWARD_SCHEDULES[Math.floor(Math.random() * exports.REWARD_SCHEDULES.length)];
}
function stagesToNextReward(run) {
    const next = run.rewardStages.find((s) => s >= run.stage);
    return next === undefined ? null : next - run.stage;
}
/** ⚠ 시작 포션(반죽 물) 개수 */
exports.START_POTIONS = 2;
/**
 * ⚠ 라운드 클리어 시 회복량. 시뮬레이션 360판으로 뽑은 값.
 * 회복을 보상 지점에 묶으면 조합 [1,3,9] 이 크게 불리해진다.
 */
exports.STAGE_HEAL_RATIO = 0.35;
function healAfterStage(run) {
    return {
        ...run,
        hp: Math.min(run.max.hp, run.hp + Math.round(run.max.hp * exports.STAGE_HEAL_RATIO)),
    };
}
/** 반죽 탄력(마나)은 전투 시작 시 채운다. 런 전체 자원이면 기술이 죽는다. */
function refillMp(run) {
    return { ...run, mp: maxMp(run.max) };
}
/** 탄력 최대치는 마법력과 같다 */
function maxMp(stats) {
    return stats.mag;
}
/** 이 도우가 감당하는 재료 자리 — 분할에서 정해진다 */
function slotsOf(run) {
    return (0, divide_1.portionOf)(run.portion).slots;
}
/** 토핑을 더 올릴 수 있는가 */
function canAddTopping(run) {
    return run.toppings.length < slotsOf(run);
}
/**
 * 토핑을 도우에 올린다.
 * 능력치는 오르지만 무게만큼 속도가 깎인다 — 그래서 '지나치기'가 살아 있다.
 *
 * 자리가 없으면 아무것도 하지 않고 그대로 돌려준다. 상한을 막는 곳이
 * Recruit 화면의 버튼 하나뿐이던 때, 화면을 거치지 않는 tools/probe.ts 가
 * 재료 9개짜리 도우로 밸런스를 재고 있었다. 방어선은 여기에 있어야 한다.
 */
function addTopping(run, topping, gain) {
    if (!canAddTopping(run))
        return run;
    const toppings = [...run.toppings, topping];
    const max = {
        hp: run.max.hp + (gain.hp ?? 0),
        atk: run.max.atk + (gain.atk ?? 0),
        mag: run.max.mag + (gain.mag ?? 0),
        spd: run.max.spd + (gain.spd ?? 0),
        luk: run.max.luk + (gain.luk ?? 0),
    };
    // 무게는 총합으로 다시 계산한다. 매번 빼면 반올림 오차가 쌓인다.
    const base = run.max.spd + (gain.spd ?? 0) + (0, topping_1.totalWeight)(run.toppings);
    max.spd = Math.max(1, base - (0, topping_1.totalWeight)(toppings));
    return {
        ...run,
        toppings,
        max,
        hp: run.hp + (gain.hp ?? 0),
        mp: Math.min(maxMp(max), run.mp + (gain.mag ?? 0)),
    };
}
/**
 * 1-8 진입 시 도우가 굳는다. 올린 토핑과 무관하게 무조건 일어난다.
 * 보너스만큼 현재 체력도 같이 올린다 — 안 그러면 강해진 느낌이 안 난다.
 */
/**
 * ⚠ 충돌 하나당 굽고 난 능력치가 이만큼 깎인다.
 *
 * 보너스 배율만 깎아서는 부족했다. 토핑이 주는 생짜 능력치가 완성도 보너스보다
 * 훨씬 커서, 충돌을 감수하고 여섯 개를 다 올리는 쪽이 여전히 이겼다
 * (시뮬레이션 99% 대 77%). 능력치 자체를 깎아야 판단이 생긴다.
 */
const CLASH_STAT_PENALTY = 0.14;
function bake(run) {
    if (run.pizza)
        return run;
    const pizza = (0, pizza_1.decidePizza)(run.toppings, run.max);
    const b = (0, pizza_1.pizzaBonus)(pizza);
    const keep = Math.max(0.4, 1 - CLASH_STAT_PENALTY * (0, pizza_1.countClashes)(run.toppings));
    const cut = (n) => Math.max(1, Math.round(n * keep));
    const max = {
        hp: Math.max(30, cut(run.max.hp + (b.stats.hp ?? 0))),
        atk: cut(run.max.atk + (b.stats.atk ?? 0)),
        mag: cut(run.max.mag + (b.stats.mag ?? 0)),
        spd: cut(run.max.spd + (b.stats.spd ?? 0)),
        luk: cut(run.max.luk + (b.stats.luk ?? 0)),
    };
    return {
        ...run,
        pizza,
        max,
        hp: Math.min(max.hp, run.hp + (b.stats.hp ?? 0)),
        mp: Math.min(maxMp(max), run.mp + (b.stats.mag ?? 0)),
    };
}
/**
 * 이번 라운드의 적을 뽑고, 만난 재료를 기록해 둔다.
 *
 * 한 판에서 같은 재료를 두 번 만나지 않게 한다. 60종에서 14마리를 뽑으면
 * 그냥 두었을 때 77% 확률로 겹친다.
 */
function drawEncounter(run, rng = Math.random) {
    const enc = (0, enemy_1.rollEncounter)(run.stage, rng, new Set(run.met));
    return {
        run: { ...run, met: [...run.met, ...enc.enemies.map((e) => e.topping.id)] },
        enc,
    };
}
function createRun(name, face, portion = 'medium', tension = 70, stretch = 'even') {
    const p = (0, divide_1.portionOf)(portion);
    const rolled = (0, dice_1.applyFace)(face);
    /*
     * 만들기 단계의 보정을 여기서 한 번에 얹는다 — 분할·둥글리기·성형.
     * 나중에 따로 더하면 최대치와 현재값이 어긋난다(신선도가 최대보다 커지는 식).
     */
    const gains = [p.gain, (0, forming_1.ballGain)(tension), (0, forming_1.stretchGain)(tension, stretch)];
    const sum = (k) => gains.reduce((n, g) => n + (g[k] ?? 0), 0);
    const max = {
        hp: Math.max(30, rolled.hp + sum('hp')),
        atk: Math.max(1, rolled.atk + sum('atk')),
        mag: Math.max(1, rolled.mag + sum('mag')),
        spd: Math.max(1, rolled.spd + sum('spd')),
        luk: Math.max(1, rolled.luk + sum('luk')),
    };
    return {
        name,
        face,
        portion,
        tension,
        stretch,
        max,
        hp: max.hp,
        mp: maxMp(max),
        stage: 1,
        rewardStages: rollSchedule(),
        topTierLeft: dice_1.DICE[face].topTier ?? 0,
        toppings: [],
        met: [],
        potions: exports.START_POTIONS,
        pizza: null,
    };
}
