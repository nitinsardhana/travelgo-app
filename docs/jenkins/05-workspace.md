\# Jenkins Workspace



\## Definition



A workspace is a directory on the Jenkins agent where source code is checked out and pipeline stages execute.



\## Workflow



GitHub

&#x20;   ↓

Agent

&#x20;   ↓

Workspace Created

&#x20;   ↓

checkout scm

&#x20;   ↓

Pipeline Execution



\## Why Workspace is Needed



\- Docker build requires Dockerfile locally

\- SonarQube scans local source code

\- Helm requires local chart files

\- Unit tests execute against local files



\## Cleanup



Traditional Agents



Workspace is cleaned using:



cleanWs()



Kubernetes Ephemeral Agents



Workspace is automatically deleted when the Pod is destroyed.



\## Interview Question



Why is checkout scm usually the first stage?



Answer...



**checkout** scm is usually the first stage because every other stage depends on having the actual source code present on the Jenkins agent/workspace before anything else can happen.



Concretely, here's why it has to come first:



The Jenkins agent starts with an empty workspace. Unlike your local machine, a fresh (or freshly cleaned) agent has no files at all — no Jenkinsfile content pulled into memory, no source files, nothing. checkout scm is what physically clones/pulls the repository onto that agent.

The Jenkinsfile itself often lives in the repo. In a typical Pipeline-as-Code setup (SCM-based pipeline), Jenkins first fetches the Jenkinsfile from the repo to know what stages to even run — so in a sense, checkout has already implicitly happened once just to read the pipeline definition. The explicit checkout scm stage re-confirms/re-syncs the full working directory (not just the Jenkinsfile) so subsequent stages have the complete codebase to work with.

Every later stage operates on files that only exist after checkout:

Build needs pom.xml / package.json / source files

Unit Test needs test files

SonarQube / Security Scan need actual code to analyze

Without checkout, all of these would fail immediately — there's nothing to build, test, or scan.

It also pins the exact commit/branch being processed — ensuring the same immutable snapshot of code is used consistently across all downstream stages (build, test, scan), so results are traceable to a specific commit SHA rather than "whatever happened to be in the workspace."



Quick interview-style one-liner:

"Because it's the dependency root of the pipeline — you can't build, test, or scan code that isn't there yet, so checkout has to run before any stage that touches source files."



Want to be notified when Claude responds?









Claude is AI and can make

