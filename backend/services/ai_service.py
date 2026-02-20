import random
from datetime import datetime


def generate_prd_from_ai(idea):

    priorities = ["High", "Medium", "Low"]

    idea_lower = idea.lower()

    feature_templates = [
        {
            "name": "Core Product Engine",
            "description": f"Enable users to solve the primary problem: {idea}",
            "priority": "High"
        },
        {
            "name": "User Dashboard",
            "description": "Provide centralized visibility into activity and progress.",
            "priority": random.choice(priorities)
        },
        {
            "name": "Analytics & Reporting",
            "description": "Track usage trends and measurable outcomes.",
            "priority": random.choice(priorities)
        }
    ]

    metric_templates = [
        {
            "name": "User Activation Rate",
            "success_criteria": "At least 60% of new users complete primary action in first session."
        },
        {
            "name": "Weekly Retention",
            "success_criteria": "40% week-over-week retention during first month."
        },
        {
            "name": "Feature Adoption Rate",
            "success_criteria": "50% of active users engage with core feature weekly."
        }
    ]

    return {
        "problem_statement": f"Currently, users face inefficiencies because {idea_lower}. There is no structured, measurable system to address this effectively.",
        
        "target_user": "Early-stage founders, product managers, and small startup teams building 0→1 products.",
        
        "features": random.sample(feature_templates, k=3),
        
        "metrics": random.sample(metric_templates, k=2)
    }
