def estimate_deployment_cost(instance_count, hourly_rate, budget_cap):
    total_cost = instance_count * hourly_rate * 720

    if total_cost > budget_cap:
        return f"REJECTED: Budget Exceeded by ${total_cost - budget_cap:.2f}!"
    else:
        return f"APPROVED: Total Estimated Cost is ${total_cost:.2f}."

print(estimate_deployment_cost(5, 0.45, 1500))
print(estimate_deployment_cost(12, 0.85, 5000))