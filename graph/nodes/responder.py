from models.schema import NutritionData, DailyGoals
from config import get_settings

settings = get_settings()

def responder_node(state: dict) -> dict:
    resolved = state.get("resolved_nutrition", [])
    items    = [NutritionData(**n) if isinstance(n, dict) else n for n in resolved]

    if not items:
        return {**state, "response_message": "❌ Could not log anything. Try again!"}

    goals = DailyGoals(
        protein_g=settings.daily_protein_goal_g,
        calories=settings.daily_calories_goal,
        carbs_g=settings.daily_carbs_goal_g,
        fat_g=settings.daily_fat_goal_g,
    )

    # Meal totals
    meal_calories  = round(sum(i.calories  for i in items), 1)
    meal_protein   = round(sum(i.protein_g for i in items), 1)
    meal_carbs     = round(sum(i.carbs_g   for i in items), 1)
    meal_fat       = round(sum(i.fat_g     for i in items), 1)

    # Per item breakdown
    breakdown = "\n".join([
        f"  • {n.food_name}: {n.calories}kcal | {n.protein_g}g protein"
        for n in items
    ])

    # Remaining toward goal
    remaining_protein = round(goals.protein_g - meal_protein, 1)
    remaining_cal     = round(goals.calories   - meal_calories, 1)

    protein_msg = (
        f"✅ Daily protein goal hit!"
        if remaining_protein <= 0
        else f"You need {remaining_protein}g more protein to hit your goal."
    )

    message = f"""✅ Logged {len(items)} item(s)!

📋 Breakdown:
{breakdown}

📊 Meal Total:
  Calories : {meal_calories} kcal
  Protein  : {meal_protein}g
  Carbs    : {meal_carbs}g
  Fat      : {meal_fat}g

🎯 {protein_msg}
   {remaining_cal} kcal remaining today."""

    return {**state, "response_message": message}