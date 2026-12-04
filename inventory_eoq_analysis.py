import math
import statistics

def analyze_inventory(items):
    """Calculates total stock value, statistical metrics, and Economic Order Quantity (EOQ)."""
    values = [item["qty"] * item["unit_price"] for item in items]
    total_value = sum(values)
    avg_value = statistics.mean(values)
    std_dev = statistics.stdev(values) if len(values) > 1 else 0.0

    print(f"Total Inventory Value: ₹{total_value:,.2f}")
    print(f"Average Item Value:    ₹{avg_value:,.2f}")
    print(f"Standard Deviation:    ₹{std_dev:,.2f}\n")

    print("--- Optimal Reorder Quantities (EOQ) ---")
    for item in items:
        # EOQ Formula: sqrt((2 * Annual Demand * Order Cost) / Holding Cost)
        eoq = math.sqrt((2 * item["annual_demand"] * item["order_cost"]) / item["holding_cost"])
        print(f"{item['name']}: {math.ceil(eoq)} units per order")

# Sample construction & hospitality inventory dataset
inventory_data = [
    {"name": "Cement Bags (50kg)", "qty": 450, "unit_price": 380, "annual_demand": 5000, "order_cost": 500, "holding_cost": 25},
    {"name": "Steel Rods (12mm)",   "qty": 200, "unit_price": 650, "annual_demand": 2400, "order_cost": 800, "holding_cost": 40},
    {"name": "Floor Tiles (Box)",   "qty": 320, "unit_price": 520, "annual_demand": 3600, "order_cost": 450, "holding_cost": 30},
]

if __name__ == "__main__":
    analyze_inventory(inventory_data)
