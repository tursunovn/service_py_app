#!/bin/bash
NAMESPACE="service-py"

echo "=== Checking ConfigMaps ==="
for cm in $(kubectl get configmap -n $NAMESPACE -o jsonpath='{.items[*].metadata.name}'); do
  if [[ $cm == *"service-py"* ]]; then
    echo "ConfigMap $cm: READY"
  fi
done

echo -e "\n=== Checking Secrets ==="
for sec in $(kubectl get secret -n $NAMESPACE -o jsonpath='{.items[*].metadata.name}'); do
  if [[ $sec == *"service-py"* ]]; then
    echo "Secret $sec: READY"
  fi
done

echo -e "\n=== Checking HPA ==="
for hpa in $(kubectl get hpa -n $NAMESPACE -o jsonpath='{.items[*].metadata.name}'); do
  DESIRED=$(kubectl get hpa $hpa -n $NAMESPACE -o jsonpath='{.spec.minReplicas}')
  CURRENT=$(kubectl get hpa $hpa -n $NAMESPACE -o jsonpath='{.status.currentReplicas}')
  if [[ "$CURRENT" -ge "$DESIRED" ]]; then
    STATUS="READY"
  else
    STATUS="NOT READY"
  fi
  echo "HPA $hpa: $STATUS (Current: $CURRENT, Desired: $DESIRED)"
done

