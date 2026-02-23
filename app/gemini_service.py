import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-flash-latest")


def get_vehicle_info(vehicle_name: str):
    try:
        prompt = f"""
        You are AutoSage, an expert automotive consultant.
        Provide a detailed and easy-to-understand review of the {vehicle_name}.
        
        Structure your response clearly using the following guidelines:
        - **Use Emojis**: Add relevant emojis to section headers (e.g., 🏎️ Performance, 💰 Price).
        - **Use Bullet Points**: List features, pros, and cons using bullet points for easy reading.
        - **Maximize Spacing**: Use DOUBLE LINE BREAKS between every paragraph and list item.
        - **Start New Lines**: Ensure every new thought or section starts on a fresh line.
        - **Be Concise**: Use simple language that a non-expert can understand.

        Include the following sections:
        1. **Overview**: A brief summary of the vehicle.
        2. **Key Specifications**: Engine, Power, Mileage, Fuel Type (use a list).
        3. **Current Price Range**: In USD and INR.
        4. **Pros & Cons**: use ✅ for Pros and ❌ for Cons.
        5. **Ideal For**: Who should buy this vehicle?
        
        Format the response in clean Markdown with generous spacing.
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"**Error:** Unable to fetch vehicle info. Please try again later.\n\n*Technical Details: {str(e)}*"

def compare_vehicles(vehicle1: str, vehicle2: str):
    try:
        prompt = f"""
        Compare the following two vehicles: {vehicle1} vs {vehicle2}.
        
        Structure your response for clarity and easy comparison:
        - **Use a Comparison Table**: Create a Markdown table for side-by-side specs comparison.
        - **Use Emojis**: Seamless integration of emojis for visual appeal.
        - **Maximize Spacing**: Use DOUBLE LINE BREAKS between every paragraph and list item.
        - **Break it Down**: Use short paragraphs and bullet points.

        Cover the following:
        1. **Quick Summary**: One sentence on each vehicle.
        2. **Performance & Handling**: 🏎️
        3. **Features & Technology**: 📱
        4. **Price & Value**: 💰 which offers better value?
        5. **Verdict**: 🏆 Which one wins and why?
        
        Format the response in clean Markdown with generous spacing.
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"**Error:** Unable to compare vehicles. Please try again later.\n\n*Technical Details: {str(e)}*"

def get_maintenance_tips(vehicle_type: str):
    try:
        prompt = f"""
        Provide expert, easy-to-follow maintenance tips for a {vehicle_type}.
        
        Format the response for maximum readability:
        - **Use Checklist Style**: Use bullet points for all tips.
        - **Use Icons**: Add emojis like 🛢️ (Oil),  टायर (Tires), 🔋 (Battery).
        - **Safety First**: Mark important safety warnings with ⚠️.
        - **Maximize Spacing**: Use DOUBLE LINE BREAKS between every tip and section.

        Cover:
        - Engine Health 🛠️
        - Tire Care 🚗
        - Battery Maintenance 🔋
        - Seasonal Care ❄️☀️
        
        Format the response in clean Markdown with generous spacing.
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"**Error:** Unable to fetch maintenance tips. Please try again later.\n\n*Technical Details: {str(e)}*"

