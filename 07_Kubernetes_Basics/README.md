# 7. Kubernetes basics: run and scale an application

## The simple idea
Docker runs containers. Kubernetes manages containers across machines: it can restart failed Pods, create more copies, and provide a stable way to reach them.

This example uses Minikube, a small Kubernetes cluster for learning.

## Step 1 — Start a local cluster
Install `kubectl` and Minikube, then:
```bash
minikube start
kubectl get nodes
```

## Step 2 — Create a Deployment
```bash
kubectl apply -f deployment.yaml
kubectl get deployments
kubectl get pods
```
A Deployment tells Kubernetes the desired number of copies. It creates and manages Pods.

## Step 3 — Expose the application
```bash
kubectl apply -f service.yaml
kubectl get services
minikube service hello-service
```
A Service gives a stable network address to reach the Pods.

## Step 4 — Scale up
```bash
kubectl scale deployment hello-deployment --replicas=3
kubectl get pods
```
Kubernetes should create three Pods.

## Step 5 — See recovery
Delete one Pod:
```bash
kubectl get pods
kubectl delete pod POD_NAME
kubectl get pods
```
Replace `POD_NAME` with a real name from `kubectl get pods`. The Deployment creates a replacement to return to three replicas.

## Step 6 — Remove the example
```bash
kubectl delete -f service.yaml
kubectl delete -f deployment.yaml
```
