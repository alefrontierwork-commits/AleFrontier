"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.rollEncounter = rollEncounter;
exports.encounterKind = encounterKind;
const topping_1 = require("./topping");
/**
 * 스테이지별 적 규격. ⚠ 시뮬레이션 360판으로 맞춘 값이다.
 *
 * 토핑 50종에 체력·공격력을 각각 적어 두지 않는다. 그러면 같은 재료가
 * 몇 라운드에 나오냐에 따라 난이도가 널뛴다. 규격은 스테이지가 정하고,
 * 토핑은 이름과 맛만 준다.
 */
const SPEC = {
    1: { kind: 'normal', count: 1, hp: [108], atk: 9, spd: [9] },
    2: { kind: 'normal', count: 1, hp: [132], atk: 10, spd: [10] },
    3: { kind: 'normal', count: 2, hp: [78, 78], atk: 7, spd: [9, 9] },
    4: { kind: 'normal', count: 2, hp: [93, 93], atk: 9, spd: [11, 11] },
    5: { kind: 'midboss', count: 1, hp: [264], atk: 14, spd: [12] },
    6: { kind: 'normal', count: 2, hp: [96, 90], atk: 9, spd: [12, 14] },
    7: { kind: 'normal', count: 2, hp: [115, 112], atk: 10, spd: [10, 12] },
    8: { kind: 'normal', count: 2, hp: [140, 127], atk: 12, spd: [13, 13] },
    9: { kind: 'normal', count: 2, hp: [161, 140], atk: 13, spd: [15, 16] },
    10: { kind: 'boss', count: 1, hp: [542], atk: 20, spd: [16] },
};
function poolFor(kind) {
    if (kind === 'midboss')
        return topping_1.MEATS;
    if (kind === 'boss')
        return topping_1.SAUCES;
    return topping_1.VEGGIES;
}
/**
 * 라운드마다 적을 새로 뽑는다. 고정 표가 아니라 매 판 달라진다.
 * 같은 라운드에 같은 재료가 둘 나오지 않게 막는다.
 *
 * 맛도 겹치지 않게 막는다. 재료는 달라도 맛이 같으면 — 홍고추와 청양고추처럼
 * 둘 다 매콤이면 — 쓰러뜨린 뒤 고를 것이 사실상 하나가 된다. 능력치도 같고
 * 열리는 기술도 같아서 "이 재료를 올릴 것인가"라는 물음이 사라진다.
 * 뽑을 게 모자라면 겹침을 허용한다. 라운드가 안 만들어지는 편이 더 나쁘다.
 */
function rollEncounter(stage, rng = Math.random, 
/** 이번 판에서 이미 만난 재료 id. 같은 얼굴을 두 번 보지 않게 뺀다. */
met) {
    const spec = SPEC[stage] ?? SPEC[10];
    const all = poolFor(spec.kind);
    // 다 만났으면 제외를 풀어 준다. 뽑을 게 없으면 라운드가 만들어지지 않는다.
    const fresh = met ? all.filter((t) => !met.has(t.id)) : all;
    const pool = [...(fresh.length >= spec.count ? fresh : all)];
    const enemies = [];
    const usedTastes = new Set();
    for (let i = 0; i < spec.count; i++) {
        // 아직 안 나온 맛만 남긴다. 남는 게 없으면 전체에서 뽑는다.
        const untasted = pool.filter((t) => !usedTastes.has(t.taste));
        const from = untasted.length > 0 ? untasted : pool;
        const topping = from[Math.floor(rng() * from.length)];
        pool.splice(pool.indexOf(topping), 1);
        usedTastes.add(topping.taste);
        enemies.push({
            name: topping.name,
            hp: spec.hp[i] ?? spec.hp[0],
            atk: spec.atk,
            spd: spec.spd[i] ?? spec.spd[0],
            taste: topping.taste,
            topping,
        });
    }
    return { kind: spec.kind, enemies };
}
function encounterKind(stage) {
    return (SPEC[stage] ?? SPEC[10]).kind;
}
