import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from config import get_settings
from models.schema import FoodItem

settings = get_settings()

EXTRACT_FUNCTION = {
    "name": "extract_food_items",
    "description": "Extract all food items from user message with quantities and units.",
    "parameters": {
        "type": "object",
        "properties": {
            "items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "name":       {"type": "string"},
                        "quantity":   {"type": "number"},
                        "unit":       {"type": "string"},
                        "raw_text":   {"type": "string"},
                        "confidence": {"type": "number"}
                    },
                    "required": ["name", "quantity", "unit", "raw_text", "confidence"]
                }
            },
            "ambiguous_items": {
                "type": "array",
                "items": {"type": "string"}
            }
        },
        "required": ["items", "ambiguous_items"]
    }
}

SYSTEM = """You are a nutrition extraction engine.
Rules:
- Extract EVERY food/drink item
- 'a banana' = 1 medium banana, 'handful of almonds' ≈ 30g
- Flag vague items like 'a sandwich' as ambiguous
- Return structured data only via function call"""

def extraction_node(state: dict) -> dict:
    message = state.get("user_message", "")

    llm = ChatOpenAI(
        model=settings.openai_model,
        temperature=0,
        openai_api_key=settings.openai_api_key,
    ).bind(
        functions=[EXTRACT_FUNCTION],
        function_call={"name": "extract_food_items"},
    )

    response = llm.invoke([
        SystemMessage(content=SYSTEM),
        HumanMessage(content=f"Extract food items from: {message}"),
    ])

    args = json.loads(
        response.additional_kwargs.get("function_call", {}).get("arguments", "{}")
    )

    items = [FoodItem(**i).model_dump() for i in args.get("items", [])]
    ambiguous = args.get("ambiguous_items", [])

    return {
        **state,
        "extracted_items": items,
        "ambiguous_items": ambiguous,
        "next_node": "calculator",
    }