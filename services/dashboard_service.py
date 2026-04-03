from db.queries import get_summary

def summary_service(filters=None):
    income, expense, category_totals, monthly_trends, recent_activity = get_summary(filters)
    return {
        "totalIncome": income,
        "totalExpense": expense,
        "netBalance": income - expense,
        "categoryTotals": category_totals,
        "monthlyTrends": monthly_trends,
        "recentActivity": recent_activity
    }