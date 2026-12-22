# Kubernetes CrashLoopBackOff Troubleshooting

## What is CrashLoopBackOff?

CrashLoopBackOff is a Kubernetes pod status that indicates a container is repeatedly crashing after starting. Kubernetes tries to restart the container but waits progressively longer between restart attempts.

## Common Causes

1. Application errors or bugs.
2. Incorrect application configuration.
3. Missing environment variables.
4. Missing Kubernetes Secrets or ConfigMaps.
5. Application cannot connect to a database or another dependency.
6. Incorrect container startup command.
7. Liveness probe failures.
8. Insufficient memory causing OOMKilled.

## Troubleshooting Steps

### Step 1: Check Pod Status

Run:

kubectl get pods -n <namespace>

Identify the pod showing CrashLoopBackOff.

### Step 2: Describe the Pod

Run:

kubectl describe pod <pod-name> -n <namespace>

Check the Events section for errors such as failed probes, missing configuration, or container termination.

### Step 3: Check Container Logs

Run:

kubectl logs <pod-name> -n <namespace>

If the container has restarted, check its previous logs:

kubectl logs <pod-name> -n <namespace> --previous

Look for application errors and startup failures.

### Step 4: Check Container Exit Reason

Run:

kubectl describe pod <pod-name> -n <namespace>

Check the container's Last State, Exit Code, and Reason.

If the reason is OOMKilled, the container may have exceeded its memory limit.

### Step 5: Check Configuration

Verify environment variables, Secrets, ConfigMaps, database connectivity, and application startup commands.

### Step 6: Check Health Probes

Review liveness and startup probe configurations. Incorrect probe settings can cause Kubernetes to restart a container before the application is ready.

## Possible Solutions

- Fix application errors identified in logs.
- Correct environment variables and configuration.
- Verify required Secrets and ConfigMaps.
- Fix database connectivity or dependency issues.
- Correct the container startup command.
- Adjust resource requests and limits when appropriate.
- Correct liveness and startup probe settings.

## Important Commands

- kubectl get pods -n <namespace>
- kubectl describe pod <pod-name> -n <namespace>
- kubectl logs <pod-name> -n <namespace>
- kubectl logs <pod-name> -n <namespace> --previous
- kubectl get events -n <namespace> --sort-by=.metadata.creationTimestamp