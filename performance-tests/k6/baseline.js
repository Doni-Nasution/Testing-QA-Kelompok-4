import { visit, guard, thresholds } from './lib/common.js';

// Baseline: 1 pengguna, 5 iterasi. Titik acuan sebelum load/stress/spike.
export const options = { vus: 1, iterations: 5, thresholds: thresholds };

export function setup() { guard(1); }
export default function () { visit(); }
