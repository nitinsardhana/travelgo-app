\# Day 1



Date



2026-08-04



Sprint



Sprint 1



Topic



Why Jenkins?



\---



**## Today's Goal**



Understand why Jenkins exists.



\---



\## Concepts Learned



\- CI

\- Manual deployment

\- Automation

\- Pull Requests

\- Webhooks



\---



\## Practical Work



\- Created docs folder

\- Created Jenkins documentation



**## Today's Realizations**



I understood that:



\- Kubernetes Jenkins agents are ephemeral.

\- Their workspace also disappears when the Pod is deleted.

\- This gives every build a clean environment.

\- Build artifacts must be stored externally before the Pod is destroyed.



\## Biggest Learning Today



Today I realized that Jenkins Controller never builds code.



It only schedules builds.



The actual execution happens on Jenkins Agents.



Another important realization was that if agents are ephemeral Kubernetes Pods, their workspace is also ephemeral and disappears when the Pod is deleted.



This ensures every build starts with a clean environment.



**## Today's Learning**



Today I understood Jenkins Executors.



An Executor is a slot inside a Jenkins Agent that runs one build.



I also learned that increasing executors does not always improve performance.



If the machine has limited CPU and RAM, too many executors create resource contention and excessive context switching.



One of the biggest realizations today was:



> More concurrency is not always better.



The number of executors should be selected based on available hardware resources and workload characteristics.


---

# Questions I Asked Today

1. Does Jenkins Controller have a workspace?

2. If Jenkins agents are ephemeral, does the workspace also disappear?

3. Why can't we configure unlimited executors?

4. What is context switching?

5. Why is checkout scm usually the first stage in a Jenkins pipeline?

6. Who actually executes the pipeline: Controller or Agent?

7. Why do we need a Build Queue?


---

# Today's Mental Model

Git Push

↓

GitHub

↓

Webhook

↓

Jenkins Controller

↓

Build Queue

↓

Jenkins Agent

↓

Executor

↓

Workspace

↓

Checkout SCM

↓

Pipeline Execution

↓

Cleanup

********************************************************************************************************************

---

# Today's Learning

Today I understood the complete Jenkins scheduling process.

I learned that:

- A Node is the machine.
- An Agent is the Jenkins process running on the machine.
- Labels help Jenkins choose the correct node.
- Executors decide how many builds a node can execute simultaneously.
- If no matching node is available, Jenkins keeps the build in the queue.
- If multiple matching nodes exist, Jenkins schedules the build on one with a free executor.

One important realization today was:

> Jenkins does not randomly execute pipelines.

It follows a well-defined scheduling process.

---

# Questions I Asked Today

- Why do we need labels?

- What is the difference between Node and Agent?

- What happens if multiple nodes have the same label?

- What happens if every matching node is offline?

- How does Jenkins choose a node?

---

# Today's Mental Model

Developer

↓

Git Push

↓

GitHub

↓

Webhook

↓

Controller

↓

Queue

↓

Labels

↓

Node

↓

Executor

↓

Workspace

↓

Checkout SCM

↓

Pipeline

↓

Cleanup