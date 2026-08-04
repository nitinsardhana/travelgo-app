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

