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
