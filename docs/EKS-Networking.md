# Amazon EKS Networking Troubleshooting

## What is EKS Networking?

Amazon EKS uses the AWS VPC Container Network Interface (VPC CNI) plugin to provide networking for Kubernetes pods.

The VPC CNI assigns VPC IP addresses to pods so they can communicate with other pods, nodes, and AWS resources.

## How Does a Pod Get an IP Address?

1. A developer deploys an application, and Kubernetes schedules a pod on a worker node.
2. The kubelet requests the container runtime to create the pod sandbox.
3. The AWS VPC CNI plugin allocates an IP address from the node's available IP pool.
4. The IP address is assigned to the pod's network interface.
5. The pod can now communicate over the VPC network.

## Common Networking Issues

1. Subnet IP address exhaustion.
2. AWS VPC CNI plugin failures.
3. Insufficient available IP addresses on worker nodes.
4. Incorrect security group rules.
5. Network ACL restrictions.
6. Incorrect route table configuration.
7. CNI plugin pods are unhealthy.

## Troubleshooting Steps

### Step 1: Check Pod Status

Run:

kubectl get pods -n <namespace>

If a pod is stuck in ContainerCreating, inspect its events.

### Step 2: Describe the Pod

Run:

kubectl describe pod <pod-name> -n <namespace>

Check the Events section for errors such as:

- FailedCreatePodSandBox
- Failed to assign an IP address
- Network plugin errors

### Step 3: Check AWS VPC CNI Pods

Run:

kubectl get pods -n kube-system

Identify the aws-node pods.

### Step 4: Check AWS VPC CNI Logs

Run:

kubectl logs <aws-node-pod-name> -n kube-system

Look for IP allocation failures and network configuration errors.

### Step 5: Check Subnet IP Availability

In the AWS console:

1. Open the VPC service.
2. Select Subnets.
3. Identify the subnet used by the worker node.
4. Check the available IPv4 addresses.

If the subnet has insufficient available IP addresses, new pod IP allocation may fail.

### Step 6: Check Node Information

Run:

kubectl get nodes -o wide

Verify node readiness and available resources.

## Possible Solutions

- Increase subnet IP capacity by adding appropriately sized subnets.
- Review VPC CNI configuration and IP allocation settings.
- Verify that aws-node pods are healthy.
- Check security groups, network ACLs, and route tables.
- Scale the worker node group when node-level IP capacity is exhausted.
- Consider using prefix delegation where supported and appropriately configured.

## Important Commands

- kubectl get pods -n kube-system
- kubectl get nodes -o wide
- kubectl describe pod <pod-name> -n <namespace>
- kubectl logs <aws-node-pod-name> -n kube-system
- kubectl get events -n <namespace> --sort-by=.metadata.creationTimestamp