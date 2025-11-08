import google.generativeai as genai
import os

# ✅ Configure your Gemini API key (set yours here)
os.environ["GOOGLE_API_KEY"] = "AIzaSyD38XM7I9d5jgvnCzIZmUfjwR14modacgM"

genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# ✅ Check available models
print("🔍 Available models:\n")
for model in genai.list_models():
    print("-", model.name)

# ✅ Test generation
print("\n⚙️ Testing text generation...\n")

model = genai.GenerativeModel("models/gemini-2.5-flash")  # updated model name
response = model.generate_content("Explain why an electric bill payment is a utilities expense.")

print("✅ Gemini API Test Successful!\n")
print(response.text)

