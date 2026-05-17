from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent


@CrewBase
class ResearchAndBlogCrew():
    """ResearchAndBlogCrew crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    # define the path of config file
    agent_config = "config/agent_config.yaml"
    task_config = "config/task_config.yaml"

    @agent()
    def report_generator(self)->Agent:
        """Report Generator Agent"""
        return Agent.from_config(self.agent_config, "report_generator")

    @agent()
    def blog_writer(self)->Agent:
        """Blog Writer Agent"""
        return Agent.from_config(self.agent_config, "blog_writer")

    @task()
    def report_task(self)->Task:
        """Report Task"""
        return Task.from_config(self.task_config, "report_task")

    @task()
    def blog_writing_task(self)->Task:
        """Blog Writing Task"""
        return Task(
            config=self.task_config, name="blog_writing_task", output_file="blogs/blog.yml"
        )
    #crew
@crew()
def crew(self)->Crew:
    return Crew(
        agents=self.agents,
        tasks=self.tasks,
        Process=Process.sequential,
            verbose=True
                    )