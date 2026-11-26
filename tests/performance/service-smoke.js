import http from 'k6/http';
import { check } from 'k6';
import { Rate } from 'k6/metrics';

const errors = new Rate('health_errors');
export const options = {
  vus: 5,
  duration: '30s',
  thresholds: { http_req_duration: ['p(95)<300'], health_errors: ['rate<0.01'] },
};
const base = __ENV.CRM_BASE_URL || 'http://localhost:8080';
export default function () {
  for (const path of ['/health/live', '/health/ready']) {
    const response = http.get(`${base}${path}`);
    const ok = check(response, { 'health returns 200': (r) => r.status === 200 });
    errors.add(!ok);
  }
}
