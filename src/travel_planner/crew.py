import os
 
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
 
 
@CrewBase
class TravelPlanner:
    """Travel Planner crew using Google Gemini."""
 
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
 
    def get_llm(self):
        return LLM(
            model=os.getenv("MODEL", "gemini/gemini-2.5-flash"),
            api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.7,
        )
 
    @agent
    def flight_finder(self) -> Agent:
        return Agent(
            config=self.agents_config["flight_finder"],
            llm=self.get_llm(),
            verbose=True,
        )
 
    @agent
    def hotel_scout(self) -> Agent:
        return Agent(
            config=self.agents_config["hotel_scout"],
            llm=self.get_llm(),
            verbose=True,
        )
 
    @agent
    def activity_planner(self) -> Agent:
        return Agent(
            config=self.agents_config["activity_planner"],
            llm=self.get_llm(),
            verbose=True,
        )
 
    @agent
    def budget_optimizer(self) -> Agent:
        return Agent(
            config=self.agents_config["budget_optimizer"],
            llm=self.get_llm(),
            verbose=True,
        )
 
    @task
    def find_flights(self) -> Task:
        return Task(
            config=self.tasks_config["find_flights"],
        )
 
    @task
    def find_hotels(self) -> Task:
        return Task(
            config=self.tasks_config["find_hotels"],
        )
 
    @task
    def plan_activities(self) -> Task:
        return Task(
            config=self.tasks_config["plan_activities"],
        )
 
    @task
    def optimize_budget(self) -> Task:
        return Task(
            config=self.tasks_config["optimize_budget"],
        )
 
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
