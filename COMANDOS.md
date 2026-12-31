# Comandos úteis

## Investigar pod com problema
kubectl get pods
kubectl describe pod <nome> | tail -15
kubectl get events --sort-by=.lastTimestamp | tail -10

## Rollback
kubectl rollout undo deployment/<nome>
kubectl rollout history deployment/<nome>

## Erros já vistos
- ImagePullBackOff + "not found": tag da imagem não existe

- OOMKilled (Exit Code 137): container passou do limits.memory. Ver "Last State" no describe.
- CrashLoopBackOff: reinícios repetidos; investigar `kubectl logs --previous` e o describe.

## Exit codes (>= 128 = morto por sinal; sinal = código - 128)
- 137 = 128 + 9  (SIGKILL): comum em OOMKilled
- 143 = 128 + 15 (SIGTERM): parada normal pedida
- 139 = 128 + 11 (SIGSEGV): falha de segmentação
- `kill -l` lista os sinais (letra L, não o número 1)

## OOMKilled / CrashLoopBackOff
- OOMKilled (Exit Code 137): container passou de limits.memory. Ver "Last State" no describe.
- CrashLoopBackOff: reinícios repetidos; ver `kubectl logs --previous` e o describe.
- Quem mata é o kernel; o Kubernetes registra o motivo e reinicia.

## CrashLoopBackOff de aplicação
- Reason: Error + Exit Code 1: a app falhou sozinha (não é OOM nem sinal)
- Ordem: describe (Last State) > logs > logs --previous
- Causa comum: variável de ambiente ou config faltando

## Probes
- readinessProbe falhou: pod fica 0/1 e sai do Service (sem reiniciar)
- livenessProbe falhou: container é reiniciado (RESTARTS sobe)
- Rolling update não derruba os pods antigos enquanto o novo não ficar Ready
- Ver: kubectl describe pod | grep -iE "probe|unhealthy|killing"
- kubectl patch/undo desalinha do arquivo: reaplicar com kubectl apply -f
