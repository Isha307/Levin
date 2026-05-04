from models.schema import FoodItem, NutritionData
from config import get_settings
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
import json

settings = get_settings()

def _estimate_nutrition(item: FoodItem) -> NutritionData:
    """Use GPT to estimate nutrition for a food item."""
    llm = ChatOpenAI(
        model=settings.openai_model,
        temperature=0,
        openai_api_key=settings.openai_api_key,
    )

    prompt = f"""Estimate nutrition for: {item.quantity} {item.unit} of {item.name}
Respond ONLY with valid JSON, no markdown:
{{"calories": 0, "protein_g": 0, "carbs_g": 0, "fat_g": 0, "fiber_g": 0}}"""

    response = llm.invoke([
        SystemMessage(content="You are a precise nutrition database. Return only valid JSON."),
        HumanMessage(content=prompt),
    ])

    data = json.loads(response.content.strip())

    return NutritionData(
        food_name=item.name,
        quantity=item.quantity,
        unit=item.unit,
        calories=data.get("calories", 0),
        protein_g=data.get("protein_g", 0),
        carbs_g=data.get("carbs_g", 0),
        fat_g=data.get("fat_g", 0),
        fiber_g=data.get("fiber_g", 0),
        source="gpt_estimated",
    )

def calculator_node(state: dict) -> dict:
    extracted = state.get("extracted_items", [])
    items = [FoodItem(**i) if isinstance(i, dict) else i for i in extracted]

    # Estimate