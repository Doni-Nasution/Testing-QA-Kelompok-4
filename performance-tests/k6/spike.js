import { visit, guard, thresholds } from './lib/common.js';

// Spike: lonjakan mendadak ke SPIKE_VUS lalu kembali normal, untuk melihat pemulihan.
const SPIKE = Number(__ENV.SPIKE_VUS || 10);

export const options = {
  stages: [
    { duration: '30s', target: 1 },
    { duration: '10s', target: SPIKE },
    { duration: '30s', target: SPIKE },
    { duration: '10s', target: 1 },
    { duration: '1m', target: 1 },
    { duration: '10s', target: 0 },
  ],
  thresholds: Object.assign({}, thresholds, {
    http_req_failed: [{ threshold: 'rate<0.05', abortOnFail: true, delayAbortEval: '10s' }],
  }),
};

export function setup() { guard(SPIKE); }
export default function () { visit(); }
