# Bibliotecas padrão do Python (nada para instalar)
import json, random, time
from http.server import BaseHTTPRequestHandler, HTTPServer

# Contadores em memória que alimentam o /metrics
metrics = {"requests": 0, "errors": 0, "latency_sum": 0.0}

# Classe que decide o que fazer a cada requisição HTTP recebida
class Handler(BaseHTTPRequestHandler):

    # Função auxiliar: monta e envia a resposta (código, corpo e tipo)
    def _send(self, code, body, ctype="application/json"):
        self.send_response(code)                    # status HTTP (200, 404, 500...)
        self.send_header("Content-Type", ctype)     # avisa o formato da resposta
        self.end_headers()                          # fecha os cabeçalhos
        self.wfile.write(body.encode())             # escreve o corpo da resposta

    # Chamada automaticamente para toda requisição GET
    def do_GET(self):
        start = time.time()                         # marca o início para medir a latência

        # /health: usado pelas probes do Kubernetes (liveness/readiness)
        if self.path == "/health":
            self._send(200, json.dumps({"status": "ok"}))

        # /metrics: formato de texto que o Prometheus sabe ler
        elif self.path == "/metrics":
            lines = [
                f"app_requests_total {metrics['requests']}",          # total de requisições
                f"app_errors_total {metrics['errors']}",              # total de erros
                f"app_latency_seconds_sum {metrics['latency_sum']:.4f}",  # soma das latências
            ]
            self._send(200, "\n".join(lines) + "\n", "text/plain")
            return                                  # sai sem contar o próprio /metrics

        # /buscar: simula uma busca de passagem, com latência entre 10 e 100 ms
        elif self.path == "/buscar":
            time.sleep(random.uniform(0.01, 0.1))
            self._send(200, json.dumps({"origem": "SP", "destino": "RJ", "preco": 89.9}))

        # /checkout: simula pagamento, com 5% de chance de falhar (gera erros para os alertas)
        elif self.path == "/checkout":
            time.sleep(random.uniform(0.05, 0.2))
            if random.random() < 0.05:
                metrics["errors"] += 1              # conta o erro
                self._send(500, json.dumps({"erro": "falha no pagamento"}))
            else:
                self._send(200, json.dumps({"pedido": "ok"}))

        # qualquer outro caminho: 404
        else:
            self._send(404, json.dumps({"erro": "nao encontrado"}))

        # atualiza as métricas depois de responder
        metrics["requests"] += 1
        metrics["latency_sum"] += time.time() - start

# Só roda o servidor se o arquivo for executado diretamente
if __name__ == "__main__":
    # 0.0.0.0 = aceita conexões de fora do container; 8080 = porta
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
