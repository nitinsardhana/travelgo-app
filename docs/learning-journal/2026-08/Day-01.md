\# Day 1



Date



2026-08-04



Sprint



Sprint 1



Topic



Why Jenkins?



\---



\## Today's Goal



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



\## Today's Realizations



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

