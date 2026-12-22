# Kubernetes ImagePullBackOff Troubleshooting

## What is ImagePullBackOff?

ImagePullBackOff is a Kubernetes pod status that indicates Kubernetes is unable to pull the requested container image from a container registry.

Kubernetes retries pulling the image with increasing delays.

## Common Causes

1. Incorrect image name or tag.
2. Docker image does not exist in the registry.
3. Missing authentication to the container registry.
4. Kubernetes does not have permission to access Amazon ECR.
5. Network connectivity issues.
6. Incorrect imagePullSecrets configuration.

## Troubleshooting Steps

### Step 1: Check Pod Status

Run:

kubectl get pods -n <namespace>

Identify the pod showing ImagePullBackOff or ErrImagePull.

### Step 2: Describe the Pod

Run:

kubectl describe pod <pod-name> -n <namespace>

Check the Events section.

Look for errors such as:
- Image not found.
- Unauthorized.
- Access denied.
- Failed to pull image.

### Step 3: Verify Image Name and Tag

Run:

kubectl get pod <pod-name> -n <namespace> -o yaml

Check the image field under the container specification.

Verify that the image name and tag are correct.

### Step 4: Check Amazon ECR Access

If the image is stored in Amazon ECR:

- Verify that the ECR repository exists.
- Verify that the image tag exists.
- Check whether the EKS worker node IAM role has the required ECR pull permissions.
- Verify registry access and network connectivity.

### Step 5: Check Image Pull Secrets

If using a private registry with imagePullSecrets:

Run:

kubectl get secrets -n <namespace>

Verify that the required registry secret exists and is correctly referenced in the pod specification.

## Possible Solutions

- Correct the image name or tag.
- Push the missing image to the registry.
- Configure the required ECR permissions.
- Fix imagePullSecrets configuration.
- Resolve registry connectivity issues.

## Important Commands

- kubectl get pods -n <namespace>
- kubectl describe pod <pod-name> -n <namespace>
- kubectl get pod <pod-name> -n <namespace> -o yaml
- kubectl get secrets -n <namespace>