# Runbook: CheckoutErrorRateHigh

## Sintoma
Taxa de erro 5xx do /checkout acima de 1% (SLO de 99%).

## Impacto
Clientes não conseguem concluir a compra.

## Diagnóstico
1. Houve deploy recente? `kubectl rollout history deployment/passagens-api`
2. Pods saudáveis? `kubectl get pods -l app=passagens-api`
3. Logs de erro: `kubectl logs -l app=passagens-api --prefix --tail=50`
4. Erro concentrado em um pod ou em todos? Ver `http_requests_total` por pod.

## Mitigação
- Deploy recente suspeito: `kubectl rollout undo deployment/passagens-api`
- Pod ruim isolado: `kubectl delete pod <nome>`

## Pós-incidente
Escrever postmortem sem culpados, com ações para evitar repetição.
