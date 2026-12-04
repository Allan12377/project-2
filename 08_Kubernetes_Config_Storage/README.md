# 8. Kubernetes configuration, storage and health

Apply the Deployment first:
```bash
kubectl apply -f app.yaml
kubectl get pods
```

## ConfigMap — ordinary settings
A ConfigMap stores non-secret configuration such as a display message. The example injects it as an environment variable.

```bash
kubectl apply -f configmap.yaml
kubectl describe configmap app-settings
```

## Secret — sensitive settings
A Secret is intended for sensitive values. Base64 is encoding, **not encryption**. In a real cluster, restrict access with RBAC and configure encryption at rest.

```bash
kubectl apply -f secret.yaml
kubectl describe secret app-secret
```

## Health checks
In `app.yaml`, `livenessProbe` checks whether the container should be restarted. `readinessProbe` checks whether it should receive traffic.

## Storage
`storage.yaml` demonstrates a PersistentVolumeClaim (PVC), which asks Kubernetes for persistent storage. Whether it binds depends on the cluster's available StorageClass or PersistentVolume.

Inspect:
```bash
kubectl get configmaps
kubectl get secrets
kubectl get pvc
kubectl describe pod -l app=demo
```

Clean up:
```bash
kubectl delete -f app.yaml
kubectl delete -f configmap.yaml
kubectl delete -f secret.yaml
kubectl delete -f storage.yaml
```
