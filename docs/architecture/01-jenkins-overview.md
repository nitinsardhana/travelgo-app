# Complete Jenkins Execution Flow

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

Build Queue

↓

Find Matching Label

↓

Find Matching Nodes

↓

Check Online Nodes

↓

Find Free Executor

↓

Create Workspace

↓

Checkout SCM

↓

Pipeline Execution

↓

Cleanup Workspace

↓

Build Complete

## What the Controller Does

The Jenkins Controller is responsible for:

- Receiving GitHub Webhooks
- Scheduling builds
- Maintaining the Build Queue
- Finding matching Nodes using Labels
- Selecting an available Executor
- Monitoring build execution
- Reporting build status

The Controller does **not** execute pipeline steps.

## What Executes the Pipeline?

Pipeline execution happens on the Jenkins Agent.

The Agent:

- Creates the Workspace
- Checks out the source code
- Runs Docker Builds
- Executes Tests
- Runs SonarQube
- Deploys Applications
- Cleans up the Workspace