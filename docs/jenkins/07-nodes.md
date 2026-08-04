\# Jenkins Nodes



\## Overview



A Jenkins Node is a machine that the Jenkins Controller uses to execute pipeline jobs.



The Controller schedules builds, while the Node performs the actual work.



A Node can be:



\- Physical Server

\- Virtual Machine (VM)

\- EC2 Instance

\- Docker Container

\- Kubernetes Pod



> \*\*Simple Definition\*\*

>

> A Jenkins Node is any machine available to Jenkins for executing builds.



\---



\# Jenkins Architecture



Developer



↓



Git Push



↓



GitHub



↓



Webhook



↓



Jenkins Controller



↓



Node



↓



Agent



↓



Executor



↓



Workspace



↓



Pipeline



\---



\## Controller vs Node



| Controller | Node |

|------------|------|

| Brain of Jenkins | Worker machine |

| Receives Webhooks | Executes builds |

| Schedules Jobs | Creates Workspace |

| Manages Queue | Runs Docker, Tests, Deployments |

| Stores Configuration | Runs Pipeline Steps |



\---



\## Node vs Agent



Many engineers confuse these terms.



\*\*Node\*\* = Machine



\*\*Agent\*\* = Jenkins software running on that machine.



Example:



EC2 Instance



↓



Java Installed



↓



Jenkins Agent Installed



↓



Connected to Jenkins Controller



↓



Becomes a Jenkins Node



\*\*Interview One-Liner\*\*



> Controller decides \*\*what\*\* to run and \*\*where\*\* to run it.

>

> Node is \*\*where\*\* the work actually runs.

>

> Agent is the Jenkins process running on that Node.



\---



\## Node Types



| Node Type | Description | Example |

|------------|-------------|----------|

| Built-in Node | Controller itself executes builds | Learning environment |

| Permanent Node | Always running | Linux VM, Windows VM, EC2 |

| Ephemeral Node | Created only for one build and deleted afterwards | Kubernetes Pod, Docker Agent |



\---



\## Enterprise Example



A banking application may have dedicated nodes for different workloads.



| Node | Labels | Purpose |

|------|---------|----------|

| Linux-01 | docker kubectl helm | Application Builds |

| Windows-01 | windows dotnet | .NET Builds |

| Terraform-01 | terraform aws | Infrastructure Deployment |

| GPU-01 | python gpu | AI / ML Training |



This separation improves security, scalability and resource utilization.



\---



\## Best Practices



\- Keep the Controller lightweight.

\- Execute builds on dedicated Nodes.

\- Prefer Ephemeral Kubernetes Agents.

\- Assign meaningful Labels to every Node.

\- Avoid running production workloads on the Controller.



\---



\## Interview Questions



\### Q1. What is a Jenkins Node?



A machine (physical, VM or container) where Jenkins executes pipeline jobs.



\---



\### Q2. What is the difference between a Controller and a Node?



Controller schedules and manages builds.



Node executes the builds.



\---



\### Q3. What is the difference between a Node and an Agent?



Node is the machine.



Agent is the Jenkins software running on that machine.



\---



\### Q4. What are Ephemeral Nodes?



Temporary Nodes created only for a build and automatically deleted afterwards.



\---



\### Q5. Why do enterprises prefer Kubernetes Nodes?



\- Auto Scaling

\- Fresh build environment

\- Better isolation

\- Lower infrastructure cost

\- Faster provisioning



\---



\### Q6. Can one Node run multiple builds simultaneously?



Yes.



If the Node has multiple Executors, it can run multiple builds in parallel.



\---



\### Q7. Does every Node have its own Workspace?



Yes.



Every Node maintains its own Workspace for each job.



\---



\### Q8. Can a Controller also be a Node?



Yes.



By default, the Controller is also a Built-in Node.



In production, heavy builds should run on dedicated Agent Nodes.



\---



\## Key Takeaways



✅ Node = Machine



✅ Agent = Jenkins process running on the Node



✅ Controller schedules builds



✅ Node executes builds



✅ Workspace is created on the Node



✅ Executors decide parallelism



✅ Labels help Jenkins select the correct Node



✅ Enterprises use multiple Nodes for different workloads

