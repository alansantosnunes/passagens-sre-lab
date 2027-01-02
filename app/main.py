# Bibliotecas padrão + a biblioteca oficial de métricas do Prometheus
import json, random, time
from http.server import BaseHTTPRequestHandler, HTTPServer
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

# Só estas rotas viram valor de label; o resto vira "other" (evita alta cardinalidade)
KNOWN_PATHS = {"/health", "/buscar", "/checkout", "/carga"}

# Contador de requisições, separado por rota e código HTTP
REQUESTS = Counter("http_requests_total", "Total de requisições", ["path", "status"])

# Histograma de latência: permite calcular p95/p99 no Prometheus
LATENCY = Histogram(
    "http_request_duration_seconds", "Latência das requisições", ["path"],
    buckets=(0.025, 0.05, 0.1, 0.15, 0.2, 0.25, 0.5, 1.0),
)

class Handler(BaseHTTPRequestHandler):
    status = 200  # guarda o código da resposta para registrar na métrica

    # Monta e envia a resposta
    def _send(self, code, body, ctype="application/json"):
        self.status = code
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.end_headers()
        self.wfile.write(body if isinstance(body, bytes) else body.encode())

    def do_GET(self):
        start = time.time()  # marca o início para medir a latência
        path = self.path if self.path in KNOWN_PATHS else "other"

        # /metrics: formato que o Prometheus lê (não conta a si mesmo)
        if self.path == "/metrics":
            self._send(200, generate_latest(), CONTENT_TYPE_LATEST)
            return

        # /health: usado pelas probes do Kubernetes
        if self.path == "/health":
            self._send(200, json.dumps({"status": "ok"}))

        # /buscar: simula busca de passagem (10 a 100 ms)
        elif self.path == "/buscar":
            time.sleep(random.uniform(0.01, 0.1))
            self._send(200, json.dumps({"origem": "SP", "destino": "RJ", "preco": 89.9}))

        # /checkout: simula pagamento (50 a 200 ms) com 5% de falha
        elif self.path == "/checkout":
            time.sleep(random.uniform(0.05, 0.2))
            if random.random() < 0.001:
                self._send(500, json.dumps({"erro": "falha no pagamento"}))
            else:
                self._send(200, json.dumps({"pedido": "ok"}))

        # /carga: queima CPU de proposito (~50 ms); so para demonstrar o HPA no laboratorio
        elif self.path == "/carga":
            fim = time.time() + 0.05
            while time.time() < fim:
                pass
            self._send(200, json.dumps({"carga": "ok"}))

        # qualquer outra rota: 404
        else:
            self._send(404, json.dumps({"erro": "nao encontrado"}))

        # registra as métricas depois de responder
        REQUESTS.labels(path=path, status=str(self.status)).inc()
        LATENCY.labels(path=path).observe(time.time() - start)

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
