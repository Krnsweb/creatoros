# Indian city tier classification.
# Tier 1 = major metros; Tier 2 = large emerging cities; Tier 3 = everything else.

TIER_1_CITIES = {
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
    "Chennai", "Pune", "Kolkata", "Ahmedabad",
}

TIER_2_CITIES = {
    "Jaipur", "Lucknow", "Kanpur", "Nagpur", "Indore",
    "Bhopal", "Visakhapatnam", "Patna", "Vadodara",
    "Coimbatore", "Agra", "Nashik", "Faridabad",
    "Meerut", "Rajkot", "Surat", "Ludhiana",
    "Kochi", "Madurai", "Varanasi", "Chandigarh",
    "Guwahati", "Bhubaneswar", "Dehradun", "Mysuru",
    "Thiruvananthapuram", "Raipur", "Ranchi", "Jodhpur",
    "Amritsar", "Gwalior", "Vijayawada", "Jabalpur",
}

# Rough city → state mapping (extend as needed).
CITY_TO_STATE = {
    "Mumbai": "Maharashtra", "Pune": "Maharashtra", "Nagpur": "Maharashtra", "Nashik": "Maharashtra",
    "Delhi": "Delhi", "Faridabad": "Haryana",
    "Bengaluru": "Karnataka", "Mysuru": "Karnataka",
    "Hyderabad": "Telangana",
    "Chennai": "Tamil Nadu", "Coimbatore": "Tamil Nadu", "Madurai": "Tamil Nadu",
    "Kolkata": "West Bengal",
    "Ahmedabad": "Gujarat", "Surat": "Gujarat", "Vadodara": "Gujarat", "Rajkot": "Gujarat",
    "Jaipur": "Rajasthan", "Jodhpur": "Rajasthan",
    "Lucknow": "Uttar Pradesh", "Kanpur": "Uttar Pradesh", "Agra": "Uttar Pradesh",
    "Meerut": "Uttar Pradesh", "Varanasi": "Uttar Pradesh",
    "Indore": "Madhya Pradesh", "Bhopal": "Madhya Pradesh", "Gwalior": "Madhya Pradesh",
    "Kochi": "Kerala", "Thiruvananthapuram": "Kerala",
    "Patna": "Bihar", "Chandigarh": "Chandigarh",
    "Visakhapatnam": "Andhra Pradesh", "Vijayawada": "Andhra Pradesh",
}