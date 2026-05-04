def test_imports():
    print("Testing imports...")
    from config import get_settings
    from models.schema import FoodItem, NutritionData, DailyLog, LevinState
    print("✅ All imports OK")
    return get_settings()

def test_config(settings):
    print(f"\nTesting config...")
    print(f"  Model   : {settings.openai_model}")
    print(f"  API Key : { print(settings.openai_api_key) if settings.openai_api_key else '❌ Missing — add to .env'}")
    print(f"  Goal    : {settings.daily_protein_goal_g}g protein/day")

def test_models():
    print("\nTesting models...")
    from models.schema import FoodItem, NutritionData, DailyLog

    item = FoodItem(name="banana", quantity=1, unit="medium", raw_text="a banana")
    log  = DailyLog()
    log.entries.append(NutritionData(food_name="banana", quantity=1, unit="medium",
                                     calories=89, protein_g=1.1, carbs_g=23, fat_g=0.3))
    print(f"  FoodItem : {item.name} x{item.quantity}")
    print(f"  Totals   : {log.totals}")
    print(f"  Remaining: {log.remaining}")
    print("✅ Models OK")

if __name__ == "__main__":
    settings = test_imports()
    test_config(settings)
    test_models()
    print("\n🎉 Phase 1 complete! Ready for Phase 2.")