import http from 'k6/http';
import { check } from 'k6';

// 20 usuários virtuais martelando /buscar por 15 segundos
export const options = { vus: 20, duration: '15s' };

export default function () {
  const res = http.get('http://localhost:8082/buscar');
  check(res, {
    'status 200': (r) => r.status === 200,
    'status 429 (bloqueado)': (r) => r.status === 429,
  });
}
