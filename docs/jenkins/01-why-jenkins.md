\# Why Jenkins?



\## Problem



Imagine TravelGo has 100 developers.



Every developer pushes code several times a day.



Without automation, someone must manually:



\- Download source code

\- Build application

\- Run unit tests

\- Perform code quality checks

\- Build Docker image

\- Deploy application



Manual execution becomes slow, repetitive, and error-prone.



\---



\## Solution



Jenkins automates these repetitive engineering tasks.



Whenever developers push code or create a Pull Request, Jenkins executes the required pipeline automatically.



\---



\## Real Company Example



Developer Rahul creates:



feature/payment-timeout



He raises a Pull Request.



GitHub immediately notifies Jenkins through a Webhook.



Jenkins validates the Pull Request.



If validation succeeds:



✓ Build



✓ Unit Tests



✓ SonarQube



✓ Security Scan



The Pull Request can now be reviewed and merged.



No deployment occurs during PR validation.



\---



\## Why Companies Use Jenkins



\- Automation

\- Consistency

\- Faster delivery

\- Better code quality

\- Reduced human error

\- Integration with hundreds of tools



\---



\## Key Point



Jenkins is \*\*not\*\* a programming language.



Jenkins is an Automation Server.



It executes commands written by engineers.



\---



\## One-Line Memory



Jenkins is a Robot DevOps Engineer.



Developers write commands.



Jenkins executes them automatically.



\---



\## Interview Questions



Q. Why is Jenkins called an Automation Server?

Because it automates the entire software delivery lifecycle — build, test, and deploy — without manual intervention. It's not just a CI tool; it's a server that continuously listens for triggers (code commits, schedules, webhooks) and executes automated pipelines, which is why it's called a "server" rather than a script or plugin.



Q. Can Jenkins build applications without developer-defined commands?

No. Jenkins itself doesn't know how to build code — it's an orchestrator, not a compiler. It relies entirely on commands defined by developers (in a Jenkinsfile, shell steps, Maven/Gradle/npm commands, etc.). Jenkins just triggers and sequences those commands; the actual build logic always comes from the team.



Q. Why should deployments not happen directly from Pull Request pipelines?

Because PR pipelines are meant for validation (build, unit tests, static analysis) on unmerged, unreviewed code — not for shipping to production. Deploying straight from a PR bypasses code review gates, risks deploying unapproved or half-finished changes, and can expose secrets/environments to untrusted branches (especially risky with forked PRs). Deployments should trigger only after merge to a protected branch, so there's an audit trail and a review gate before anything reaches an environment.

\---



\## Best Practices



Never deploy directly from Pull Request validation.



Validate first.



Deploy only after successful merge.



