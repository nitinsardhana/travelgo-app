\# Jenkins CI/CD Architecture



\## Flow Diagram (Mermaid — renders directly on GitHub)



```mermaid

flowchart TD

&#x20;   A\[Developer] -->|git push| B\[GitHub Repo]

&#x20;   B -->|Pull Request opened| C\[Webhook Trigger]

&#x20;   C --> D\[Jenkins: PR Validation Pipeline]



&#x20;   subgraph PR\_Pipeline \[PR Pipeline - No Deployment]

&#x20;       D --> E\[Checkout Code]

&#x20;       E --> F\[Build]

&#x20;       F --> G\[Unit Tests]

&#x20;       G --> H\[SonarQube - Code Quality]

&#x20;       H --> I\[Security Scan]

&#x20;       I --> J\[Report Status back to GitHub PR]

&#x20;   end



&#x20;   J --> K{Tech Lead Approval?}

&#x20;   K -- Rejected --> L\[Feedback to Developer]

&#x20;   L --> A



&#x20;   K -- Approved --> M\[Merge to Main Branch]

&#x20;   M -->|Webhook Trigger| N\[Jenkins: Post-Merge Pipeline]



&#x20;   subgraph Deploy\_Pipeline \[Post-Merge Pipeline - Deployment]

&#x20;       N --> O\[Checkout Main]

&#x20;       O --> P\[Build Artifact]

&#x20;       P --> Q\[Deploy to Dev Environment]

&#x20;   end

```



\## Key Design Principles

\- \*\*PR Pipeline\*\* only validates (build, test, quality, security scan) — it never deploys.

\- \*\*Deployment Pipeline\*\* runs separately, triggered only after merge to the protected branch.

\- \*\*Tech Lead Approval\*\* acts as the human gate between validation and merge.

\- This separation prevents unreviewed/unmerged code from ever reaching an environment.


****************************************************************************************************************************************************************************************************************************************************

## Jenkins Execution Flow

Developer

↓

GitHub

↓

Webhook

↓

Jenkins Controller

↓

Build Queue

↓

Agent

↓

Executor

↓

Workspace

↓

Pipeline Execution

↓

Build Result

↓

Cleanup

*********************************************************************************************************************************************************************************************************************************************************

