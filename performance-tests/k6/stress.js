import { visit, guard, thresholds } from './lib/common.js';

// Stress: naik bertahap sampai MAX_VUS untuk mencari titik jenuh. Berhenti otomatis bila error > 5%.
const MAX = Number(__ENV.MAX_VUS || 10);
const STEP = __ENV.STEP || '1m';
const level = (f) => Math.max(1, Math.ceil(MAX * f));

export const options = {
  stages: [
    { duration: STEP, target: level(0.25) },
    { duration: STEP, target: level(0.5) },
    { duration: STEP, target: level(0.75) },
    { duration: STEP, target: level(1) },
    { duration: '30s', target: 0 },
  ],
  thresholds: Object.assign({}, thresholds, {
    http_req_failed: [{ threshold: 'rate<0.05', abortOnFail: true, delayAbortEval: '10s' }],
  }),
};

export function setup() { guard(MAX); }
export default function () { visit(); }
