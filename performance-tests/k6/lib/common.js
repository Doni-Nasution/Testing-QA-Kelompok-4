import http from 'k6/http';
import exec from 'k6/execution';
import { check, sleep } from 'k6';

// Pengaman SUT: situs produksi milik pihak lain. Uji beban hanya dengan izin tertulis pemilik
// (OWNER_PERMISSION=yes) atau terhadap instance lokal/staging (BASE_URL=...).
export const PROD_HOST = 'wave-projects-center-id.vercel.app';
export const BASE_URL = (__ENV.BASE_URL || `https://${PROD_HOST}`).replace(/\/+$/, '');
export const HARD_CAP_VUS = 50;

// TODO: samakan bobot rute dengan performance-tests/workload-model.md (Fiyado)
export const ROUTES = [
  { path: '/', weight: 5 },
  { path: '/chat', weight: 3 },
  { path: '/checkout', weight: 2 },
];

// TODO: samakan ambang dengan docs/01-planning/performance-test-plan.md (Doni)
export const thresholds = {
  http_req_failed: ['rate<0.01'],
  http_req_duration: ['p(95)<2000'],
};

const REQUEST_PARAMS = {
  headers: { 'User-Agent': 'QA-Student-Project/Kelompok4 (perf-test)' },
};

export function guard(maxVus) {
  if (maxVus > HARD_CAP_VUS) {
    throw new Error(`VU maksimum ${maxVus} melebihi batas keselamatan ${HARD_CAP_VUS}.`);
  }
  if (BASE_URL.indexOf(PROD_HOST) !== -1 && __ENV.OWNER_PERMISSION !== 'yes') {
    throw new Error(
      'Target adalah SUT produksi. Uji beban dibatalkan: butuh izin tertulis pemilik ' +
      '(set OWNER_PERMISSION=yes) atau arahkan BASE_URL ke instance lokal/staging.'
    );
  }
}

const TOTAL_WEIGHT = ROUTES.reduce((sum, r) => sum + r.weight, 0);

export function pickRoute() {
  let n = Math.random() * TOTAL_WEIGHT;
  for (const route of ROUTES) {
    n -= route.weight;
    if (n <= 0) return route.path;
  }
  return ROUTES[0].path;
}

export function visit() {
  const path = pickRoute();
  const params = Object.assign({}, REQUEST_PARAMS, { tags: { name: path } });
  const res = http.get(`${BASE_URL}${path}`, params);
  check(res, { 'status 200': (r) => r.status === 200 });
  if (res.status === 403 || res.status === 429) {
    exec.test.abort(`SUT membatasi/menolak (HTTP ${res.status}). Berhenti; jangan menaikkan laju.`);
  }
  sleep(1 + Math.random()); // think time 1-2 detik per VU
}
