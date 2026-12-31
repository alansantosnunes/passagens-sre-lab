# Postmortem: taxa de erro elevada no /checkout

**Data:** 31/12/2026
**Severidade:** crítica (simulada)
**Status:** resolvido
**Natureza:** incidente simulado em ambiente de laboratório (kind)

## Resumo
O endpoint /checkout da API passagens-api respondeu com erro 500 em
~5% das requisições (medido entre ~4% e ~10% em janelas curtas), acima do
limite do SLO de 99% de sucesso. O alerta CheckoutErrorRateHigh disparou,
o problema foi corrigido com um novo deploy e o SLI voltou a ~1,00.

## Impacto
- Cerca de 1 em cada 20 checkouts falhava.
- O SLI de sucesso ficou entre ~0,90 e ~0,97 por cerca de 1h30 (a meta era 0,99).
- Impacto simulado: nenhum cliente real afetado.

## Linha do tempo (horário de Brasília, aproximado)
- ~00:55: versão 0.3 em execução com tráfego contínuo; SLI abaixo de 0,99.
- ~00:57: alerta CheckoutErrorRateHigh passa a FIRING (após `for: 2m`).
- ~01:02: confirmada taxa de erro ~9,8% na janela de 5 min.
- ~01:05: investigação por pod e status; erros distribuídos, sem pod anômalo.
- ~01:20: correção aplicada no código (taxa de falha de 5% para 0,1%) e imagem 0.4 publicada.
- ~01:25: rollout concluído, 2 pods em 0.4.
- ~01:28: SLI volta a ~1,00.
- ~01:35: alerta confirmado como INACTIVE.

## Causa raiz
Falha injetada de propósito no código (`random.random() < 0.05` no
/checkout), simulando um erro de pagamento intermitente. A taxa de 5% ficou
cinco vezes acima do orçamento de erro do SLO (1%).

## Detecção
Alerta de SLO no Prometheus, baseado na regra de gravação
`checkout:sli_success:ratio_rate5m`. Funcionou: disparou após ~2 min acima do limite.

## Resolução
Taxa de falha reduzida para 0,1% e novo deploy (imagem 0.4) com rolling
update, sem downtime. Rollback para 0.2 estava disponível.

## O que funcionou
- Alerta disparou e resolveu corretamente.
- Rolling update manteve o serviço no ar durante a troca.
- Métricas com labels (path, status) permitiram isolar o /checkout das probes.
- Runbook já existia e foi seguido (docs/runbooks/checkout-errors.md).

## O que não funcionou / aprendizados
- Com pouco tráfego, a taxa de erro oscilou muito (4% a 10%); janelas curtas
  e baixo volume geram leituras instáveis.
- O p95 de latência parecia 0,24 s só pela posição dos buckets do histograma;
  após ajustar os buckets, ficou perto de 0,19 s.
- O `kubectl port-forward` prende a um pod e quebra a cada rollout.
- Nenhum receiver no Alertmanager: o alerta disparou, mas ninguém foi notificado.

## Ações para evitar repetição
| Ação | Tipo | Prioridade |
|------|------|-----------|
| Configurar receiver no Alertmanager (e-mail ou chat) | Detecção | Alta |
| Alertas por burn rate (janelas curta e longa) com volume mínimo | Detecção | Alta |
| Dashboard de SLO no Grafana (SLI, error budget restante) | Observabilidade | Média |
| Rollout gradual (canary) com checagem automática de SLI antes de promover | Prevenção | Média |
| Teste de carga no pipeline para validar taxa de erro antes do deploy | Prevenção | Média |
| Desativar scrapes inúteis do kind (etcd, scheduler etc.) para reduzir ruído | Ruído | Baixa |
