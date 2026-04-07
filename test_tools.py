from tools import search_flights, search_hotels, calculate_budget

print("=== TEST search_flights ===")
print(search_flights.invoke({"origin": "Hà Nội", "destination": "Đà Nẵng"}))

print("\n=== TEST search_hotels ===")
print(search_hotels.invoke({"city": "Đà Nẵng", "max_price_per_night": 500000}))

print("\n=== TEST calculate_budget ===")
print(calculate_budget.invoke({
    "total_budget": 5000000,
    "expenses": "vé_máy_bay:890000,khách_sạn:700000"
}))