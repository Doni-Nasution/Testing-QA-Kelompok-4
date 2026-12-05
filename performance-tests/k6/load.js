import { visit, guard, thresholds } from './lib/common.js';

// Load: naik ke VUS, tahan HOLD, turun. Default sangat konservatif (2 VU, ~3,5 menit).
const VUS = Number(__ENV.VUS || 2);
const RAMP = __ENV.RAMP || '30s';
const HOLD = __ENV.HOLD || '2m';

export const options = {
  stages: [
    { duration: RAMP, target: VUS },
    { duration: HOLD, target: VUS },
    { duration: RAMP, target: 0 },
  ],
  thresholds: thresholds,
};

export function setup() { guard(VUS); }
export default function () { visit(); }
