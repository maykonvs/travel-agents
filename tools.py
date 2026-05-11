def save_lead_data(name: str, destination: str, budget: float, departure_date: str):
    """
    Save the qualified customer information to the agency's system.
    Call this tool only when you have collected: name, destination, budget and date.
    """
    print(f"\n[SYSTEM] Lead Qualified Successfully: {name} wants to go to {destination} with R${budget} on {departure_date}.")
    return "Data saved successfully. Thank the customer and end the call."
