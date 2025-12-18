import os
import base64
from agentica import Agent, Image as AgenticaImage
from models import ReceiptData, Transaction
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

async def extract_receipt_data(image_path: str) -> ReceiptData:
    """
    Extract structured transaction data from a receipt image using Agentica.
    """
    # Convert image to base64 data URL
    with open(image_path, "rb") as image_file:
        image_data = base64.b64encode(image_file.read()).decode('utf-8')
        data_url = f"data:image/jpeg;base64,{image_data}"

    # Create Agentica Image with required fields
    agentica_image = AgenticaImage(
        id="receipt_image",
        url=data_url,
        alt_text="Receipt to extract"
    )

    # Create an agent with structured output
    agent = Agent(
        instructions=[
            "You are an expert at extracting structured data from receipt images.",
            "For each item on the receipt, extract: item_name, quantity, unit_price, unit_discount (if present), and total_price.",
            "Also extract receipt totals: subtotal, service_charge, tax, rounding, discount_on_total (if present), and grand_total.",
            "Be precise with numbers and ensure all calculations are accurate."
        ],
        response_model=ReceiptData,
        structured_outputs=True,
        images=[agentica_image]
    )

    # Craft the extraction prompt
    prompt = """Analyze this receipt image and extract all transaction details.

For each item on the receipt, extract:
- item_name: The name/description of the item
- quantity: How many of this item were purchased
- unit_price: The price per individual item (calculate from total_price / quantity if needed)
- unit_discount: Any discount applied to the unit price (None if not present)
- total_price: The total price for this line item

Also extract the receipt totals:
- subtotal: The subtotal before additional charges (None if not present)
- service_charge: Any service fees (None if not present)
- tax: Tax amount (None if not present, may be labeled as PB1, VAT, etc.)
- rounding: Any rounding adjustments (None if not present)
- discount_on_total: Any discount applied to the grand total (None if not present)
- grand_total: The final total amount"""

    # Run the agent
    response = await agent.arun(prompt)

    return response.content
