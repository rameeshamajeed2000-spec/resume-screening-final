# trip_planner.py

def plan_trip(destination, days, budget, travel_type):
    itinerary = []

    for day in range(1, days + 1):
        if travel_type == "family":
            activity = f"Visit famous attractions in {destination}"
        elif travel_type == "friends":
            activity = f"Adventure activities and local food in {destination}"
        else:
            activity = f"Relaxation and sightseeing in {destination}"

        itinerary.append(f"Day {day}: {activity}")

    return {
        "destination": destination,
        "days": days,
        "budget": budget,
        "itinerary": itinerary
    }
