\# Jenkins Interview Questions



This document contains commonly asked Jenkins interview questions collected while building the TravelGo platform.



\---



\# Topics Covered



\- Controller

\- Build Queue

\- Agent

\- Workspace

\- Executors

\- Nodes

\- Labels

\- Webhooks \*(Coming Soon)\*

\- Multibranch Pipelines \*(Coming Soon)\*

\- Shared Libraries \*(Coming Soon)\*

\- Credentials \*(Coming Soon)\*

\- Kubernetes Agents \*(Coming Soon)\*



\---



\# Controller



\## Q1. What is a Jenkins Controller?



\*\*Answer:\*\*



The Jenkins Controller is the brain of Jenkins.



Responsibilities:



\- Receives Webhooks

\- Schedules builds

\- Maintains the Build Queue

\- Stores Jobs and Configuration

\- Assigns builds to Agents



The Controller should not execute heavy build workloads in enterprise environments.



\---



\## Q2. Does the Jenkins Controller have a Workspace?



\*\*Answer:\*\*



Yes.



If using the Built-in Node, the Controller also has a Workspace.



In enterprise environments, builds usually run on dedicated Agents, so Workspaces are created on those Agents instead.



\---



\## Q3. Does the Jenkins Controller execute pipeline steps?



\*\*Answer:\*\*



No.



The Controller schedules builds and assigns them to Agents.



Pipeline steps execute on Jenkins Agents.



\---



\# Build Queue



\## Q4. What is the Jenkins Build Queue?



\*\*Answer:\*\*



The Build Queue temporarily stores builds that cannot start immediately.



A build remains in the queue until:



\- A matching Node is available

\- A free Executor is available



\---



\## Q5. When does a build stay in the queue?



\*\*Answer:\*\*



A build stays in the queue when:



\- No matching Node exists

\- Matching Nodes are offline

\- All Executors are busy



\---



\# Agent



\## Q6. What is a Jenkins Agent?



\*\*Answer:\*\*



A Jenkins Agent is the Jenkins software running on a Node.



It performs the actual pipeline execution.



\---



\# Workspace



\## Q7. What is a Jenkins Workspace?



\*\*Answer:\*\*



A Workspace is a directory created on the Node where Jenkins stores:



\- Source Code

\- Build Files

\- Test Reports

\- Temporary Files



\---



\## Q8. Why is `checkout scm` usually the first stage?



\*\*Answer:\*\*



Because the repository must be cloned into the Workspace before Docker builds, tests, SonarQube scans or deployments can execute.



\---



\# Executors



\## Q9. What is a Jenkins Executor?



\*\*Answer:\*\*



An Executor is a slot on a Jenkins Agent that executes one build at a time.



Example:



\- 1 Executor = 1 Concurrent Build

\- 4 Executors = 4 Concurrent Builds



\---



\## Q10. Why shouldn't we configure too many Executors?



\*\*Answer:\*\*



Because builds compete for:



\- CPU

\- RAM

\- Disk I/O

\- Network



Too many Executors increase Context Switching and reduce build performance.



\---



\## Q11. What is Context Switching?



\*\*Answer:\*\*



Context Switching is when the CPU pauses one process, saves its state, and switches to another process so multiple processes can share CPU time.



Too much Context Switching reduces overall system performance.



\---



\# Nodes



\## Q12. What is a Jenkins Node?



\*\*Answer:\*\*



A Jenkins Node is a machine where Jenkins executes pipeline jobs.



A Node can be:



\- Physical Server

\- Virtual Machine

\- EC2 Instance

\- Docker Container

\- Kubernetes Pod



\---



\## Q13. What is the difference between a Controller and a Node?



\*\*Answer:\*\*



| Controller | Node |

|------------|------|

| Schedules Builds | Executes Builds |

| Maintains Queue | Creates Workspace |

| Stores Configuration | Runs Pipeline Steps |



\---



\## Q14. What is the difference between a Node and an Agent?



\*\*Answer:\*\*



Node = Machine



Agent = Jenkins software running on that machine.



\---



\## Q15. What are Ephemeral Nodes?



\*\*Answer:\*\*



Ephemeral Nodes are temporary Nodes created only for one build.



After the build completes, they are automatically deleted.



Example:



\- Kubernetes Pods

\- Docker Agents



\---



\## Q16. Why do enterprises prefer Kubernetes Agents?



\*\*Answer:\*\*



Because they provide:



\- Auto Scaling

\- Fresh Build Environment

\- Better Isolation

\- Lower Infrastructure Cost

\- Faster Provisioning



\---



\## Q17. Can one Node execute multiple builds?



\*\*Answer:\*\*



Yes.



If multiple Executors are configured, one Node can execute multiple builds simultaneously.



\---



\## Q18. Does every Node have its own Workspace?



\*\*Answer:\*\*



Yes.



Each Node creates and maintains its own Workspace.



\---



\# Labels



\## Q19. What are Jenkins Labels?



\*\*Answer:\*\*



Labels are tags assigned to Jenkins Nodes.



The Controller uses Labels to select the correct Node for executing a pipeline.



\---



\## Q20. What happens if multiple Nodes have the same Label?



\*\*Answer:\*\*



Jenkins selects one of the matching Nodes that has a free Executor.



This helps distribute builds across multiple Nodes.



\---



\## Q21. What happens if all matching Nodes are offline?



\*\*Answer:\*\*



The build waits in the Build Queue until a matching Node becomes available or the build is cancelled.



\---



\# Quick Revision



\### Controller



\- Brain of Jenkins

\- Schedules Builds

\- Maintains Queue



\### Agent



\- Jenkins software

\- Executes Pipeline



\### Node



\- Machine where builds run



\### Workspace



\- Working directory for builds



\### Executor



\- Slot that executes one build



\### Label



\- Tag used to select the correct Node



\### Build Queue



\- Holds builds waiting for a Node or Executor



\### Context Switching



\- CPU switching between multiple processes



\---



\# One-Line Interview Revision



\- Controller → Decides \*\*what\*\* runs and \*\*where\*\*.

\- Node → Machine where builds execute.

\- Agent → Jenkins process running on the Node.

\- Workspace → Folder where the build runs.

\- Executor → One slot that runs one build.

\- Label → Tag used to select the correct Node.

\- Build Queue → Waiting area for builds.

\- Context Switching → CPU switching between running processes.

