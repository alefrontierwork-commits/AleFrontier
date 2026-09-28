"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.DICE = exports.PERFECT_NAME = exports.PERFECT_FERMENT = exports.FERMENT_TIERS = exports.FACES = void 0;
exports.doughName = doughName;
exports.applyFace = applyFace;
exports.rollDice = rollDice;
const character_1 = require("./character");
exports.FACES = [1, 2, 3, 4, 5, 6];
/**
 * 숙성도 구간별 이름. 0~99 를 20 씩 다섯으로 나눈다.
 *
 * ⚠ 이름을 표에 따로 적어 두면 안 된다. 그렇게 두었더니 숙성도 95% 인데
 * '응애 도우'가 나왔다 — 게이지와 이름이 서로를 모르니 어긋날 자리가 생겼다.
 * 이름은 저장하지 않고 숙성도에서 뽑는다. 어긋날 수가 없다.
 */
exports.FERMENT_TIERS = [
    { min: 0, name: '응애 도우' },
    { min: 20, name: '근본 도우' },
    { min: 40, name: '좀 치는 도우' },
    { min: 60, name: '도우 GOAT' },
    { min: 80, name: '도우의 현자' },
];
/** 완전 발효. 다섯 구간 위에 홀로 있는 이름이라 구간표에 넣지 않는다. */
exports.PERFECT_FERMENT = 100;
exports.PERFECT_NAME = '태초의 도우';
/** 숙성도 → 이름. 화면에 보이는 % 와 이름은 언제나 이 함수로 이어진다. */
function doughName(ferment) {
    if (ferment >= exports.PERFECT_FERMENT)
        return exports.PERFECT_NAME;
    let hit = exports.FERMENT_TIERS[0];
    for (const t of exports.FERMENT_TIERS)
        if (ferment >= t.min)
            hit = t;
    return hit.name;
}
/**
 * ⚠ 수치는 시뮬레이션(npm run sim)으로 맞춘 값이다.
 * 눈별 클리어율이 한쪽으로 쏠리면 이 표만 고친다. 다른 파일은 손댈 필요 없다.
 *
 * 숙성도는 여섯 눈이 각자 다른 구간에 앉도록 벌려 두었다. 몰아 두면 여섯 결과가
 * 두세 이름을 나눠 쓰게 되어 이름이 결과를 구분하지 못한다.
 *
 * 이름이 등급 사다리처럼 읽히지만 여섯 결과에 우열은 없다. 클리어율이
 * 45~73% 로 비슷하게 맞춰져 있고, 그래야 '나쁘게 시작해도 선택으로 만회'가
 * 성립한다. 덜 발효된 반죽은 그만큼 단단하다 — 그래서 1번이 가장 튼튼하다.
 */
const SPEC = {
    1: {
        face: 1,
        temp: 2,
        ferment: 16,
        desc: `${character_1.STAT_LABEL.hp} +40`,
        favors: '맞아가며 버티는 도우 · 담백한 재료',
        stats: { hp: 40 },
    },
    2: {
        face: 2,
        temp: 9,
        ferment: 33,
        desc: `${character_1.STAT_LABEL.atk} +10`,
        favors: '직접 때려잡는 도우 · 매콤한 재료',
        stats: { atk: 10 },
    },
    3: {
        face: 3,
        temp: 5,
        ferment: 51,
        // 이 값은 기술 위력이자 기술을 쓸 밑천을 겸한다. 같은 수치라도 두 몫을 한다.
        desc: `${character_1.STAT_LABEL.mag} +12`,
        favors: '기술로 풀어 가는 도우 · 진한 재료',
        stats: { mag: 12 },
    },
    4: {
        face: 4,
        temp: 8,
        ferment: 68,
        desc: `${character_1.STAT_LABEL.spd} +8`,
        favors: '선공과 회피 · 향긋한 재료',
        stats: { spd: 8 },
    },
    5: {
        face: 5,
        temp: 6,
        ferment: 86,
        desc: `${character_1.STAT_LABEL.luk} +8`,
        favors: '보상 등급과 결정타 · 새콤한 재료',
        stats: { luk: 8 },
    },
    6: {
        face: 6,
        temp: 0,
        ferment: exports.PERFECT_FERMENT,
        // 유일하게 능력치가 아닌 눈. 횟수로 다른 눈과 무게를 맞춘다.
        // 1회일 때 클리어율이 27% 로 혼자 처져 2회로 올렸다 (시뮬레이션 360판).
        // 매 스테이지 확정으로 바꾸려면 이 숫자만 올리면 된다.
        desc: '보상 2회의 티어가 최고 등급으로 확정',
        favors: '어느 방향이든 — 초반에 좋은 카드가 몰려 온다',
        topTier: 2,
    },
};
/** 이름은 여기서 한 번만 붙는다. 손으로 적을 곳이 없다. */
exports.DICE = Object.fromEntries(exports.FACES.map((f) => [f, { ...SPEC[f], name: doughName(SPEC[f].ferment) }]));
/** 눈이 적용된 시작 스탯. BASE_STATS 는 건드리지 않는다. */
function applyFace(face) {
    const add = exports.DICE[face].stats ?? {};
    return {
        hp: character_1.BASE_STATS.hp + (add.hp ?? 0),
        atk: character_1.BASE_STATS.atk + (add.atk ?? 0),
        mag: character_1.BASE_STATS.mag + (add.mag ?? 0),
        spd: character_1.BASE_STATS.spd + (add.spd ?? 0),
        luk: character_1.BASE_STATS.luk + (add.luk ?? 0),
    };
}
/** 굴림은 여기 한 곳에서만 일어난다. 리롤 불가라 호출부가 늘어나면 안 된다. */
function rollDice() {
    return (1 + Math.floor(Math.random() * 6));
}
