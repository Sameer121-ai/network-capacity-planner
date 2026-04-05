from datetime import datetime

def analyze_capacity(sites):
    recommendations = []
    for site in sites:
        utilization = site["current_traffic_gbps"] / site["total_capacity_gbps"] * 100 if site["total_capacity_gbps"] > 0 else 0
        if utilization >= 90:
            action = "Upgrade Now"
            priority = "Critical"
            recommendation = f"Immediately add capacity. Current utilization {round(utilization,1)}% is critical."
        elif utilization >= 75:
            action = "Plan Upgrade"
            priority = "High"
            recommendation = f"Plan capacity upgrade within 30 days. Utilization at {round(utilization,1)}%."
        elif utilization >= 60:
            action = "Monitor"
            priority = "Medium"
            recommendation = f"Monitor closely. Utilization at {round(utilization,1)}%. Plan for next quarter."
        elif utilization <= 20:
            action = "Decommission"
            priority = "Low"
            recommendation = f"Consider decommissioning hardware. Utilization only {round(utilization,1)}%."
        else:
            action = "Hold"
            priority = "Low"
            recommendation = f"No action needed. Utilization at {round(utilization,1)}% is optimal."
        recommendations.append({
            "Site Name": site["site_name"],
            "Region": site["region"],
            "Device Type": site["device_type"],
            "Total Capacity (Gbps)": site["total_capacity_gbps"],
            "Current Traffic (Gbps)": site["current_traffic_gbps"],
            "Utilization (%)": round(utilization, 1),
            "Action": action,
            "Priority": priority,
            "Recommendation": recommendation,
            "Last Updated": datetime.now().strftime("%Y-%m-%d %H:%M")
        })
    return recommendations

def get_summary(recommendations):
    total = len(recommendations)
    critical = len([r for r in recommendations if r["Priority"] == "Critical"])
    high = len([r for r in recommendations if r["Priority"] == "High"])
    medium = len([r for r in recommendations if r["Priority"] == "Medium"])
    low = len([r for r in recommendations if r["Priority"] == "Low"])
    upgrade_now = len([r for r in recommendations if r["Action"] == "Upgrade Now"])
    decommission = len([r for r in recommendations if r["Action"] == "Decommission"])
    return {"total": total, "critical": critical, "high": high, "medium": medium, "low": low, "upgrade_now": upgrade_now, "decommission": decommission}
