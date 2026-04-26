from travel_planner.crew import TravelPlanner
 
 
def run():
    inputs = {
        "origin": "delhi",
        "destination": "chennai",
        "dates": "May 15-20, 2026",
        "num_days": "5",
        "travel_style": "boutique luxury",
        "budget": "$3000"
}
 
    TravelPlanner().crew().kickoff(inputs=inputs)
 
 
if __name__ == "__main__":
    run()
