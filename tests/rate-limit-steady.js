import http from 'k6/http';
import { check } from 'k6';

// 8 requisições por segundo, constantes, por 20 s (limite configurado: 5/s)
export const options = {
  scenarios: {
    steady: {
      executor: 'constant-arrival-rate',
      rate: 8, timeUnit: '1s', duration: '20s',
      preAllocatedVUs: 10,
    },
  },
};

export default function () {
  const res = http.get('http://localhost:8082/buscar');
  check(res, {
    'status 200': (r) => r.status === 200,
    'status 429 (bloqueado)': (r) => r.status === 429,
  });
}
