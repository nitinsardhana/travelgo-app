Q. Does Jenkins Controller have a workspace?



Answer:



Yes.



When using the built-in agent, the controller also has a workspace.



In enterprise environments, builds usually run on separate agents, so workspaces are created on those agents instead.



Q. Does Jenkins Controller execute pipeline steps?



Answer:



No.



The Controller schedules builds and assigns them to agents.



Pipeline steps execute on Jenkins Agents.



\--------------------------------



Q. Does Jenkins Controller have a workspace?



Answer:



Yes.



When using the built-in agent.



In enterprise environments, workspaces are usually created on separate agents.



\--------------------------------



Q. Why is checkout scm usually the first stage?



Answer:



Because the repository must be cloned into the workspace before Docker builds, SonarQube scans, tests, or Helm deployments can execute.



\--------------------------------------------------



Q. What is a Jenkins Executor?



Answer:



An Executor is a slot on a Jenkins Agent that executes one build at a time.



\--------------------------------------------------



Q. Why shouldn't we configure too many executors?



Answer:



Because builds compete for CPU, RAM, Disk I/O and Network resources.



Too many executors increase context switching and reduce overall build performance.



\--------------------------------------------------



Q. What is Context Switching?



Answer:



Context switching is the process where the CPU saves the state of one running process and loads another so multiple processes can share CPU time.



Excessive context switching reduces performance because the CPU spends more time switching than executing useful work.



\--------------------------------------------------



Q. What is a Jenkins Node?



Answer:



A Node is a machine that Jenkins uses to execute builds.



\--------------------------------------------------



Q. What is the difference between a Node and an Agent?



Answer:



A Node is the machine.



An Agent is the Jenkins software running on that machine.



\--------------------------------------------------



Q. What are Jenkins Labels?



Answer:



Labels are tags assigned to Jenkins Nodes.



The Jenkins Controller uses labels to select the correct node for executing a pipeline.



\--------------------------------------------------



Q. What happens if multiple nodes have the same label?



Answer:



Jenkins selects one of the matching nodes that has a free executor.



\--------------------------------------------------



Q. What happens if all matching nodes are offline?



Answer:



The build remains in the queue until a matching node becomes available or the build is aborted.

