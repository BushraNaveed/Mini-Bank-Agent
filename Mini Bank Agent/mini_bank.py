from openai import OpenAI

# ==== STEP 1: Apna API key yahan daalo ====
client = OpenAI(api_key="sk-XXXX_REPLACE_WITH_YOUR_KEY_XXXX")

# ==== STEP 2: Input guardrails ====
action = input("What do you want to do? (balance / transfer / dispute): ").strip().lower()
if action not in ["balance", "transfer", "dispute"]:
    print("❌ Invalid action. Please choose balance, transfer, or dispute.")
    exit()

amount = 0
if action == "transfer":
    try:
        amount = float(input("Enter amount to transfer: "))
        if amount <= 0:
            print("❌ Amount must be positive.")
            exit()
    except ValueError:
        print("❌ Please enter a valid number.")
        exit()

# ==== STEP 3: Fraud handoff rule ====
if action == "transfer" and amount > 5000:
    print("⚠️ Transfer too large. Escalating to fraud specialist...")
    exit()

# ==== STEP 4: System context ====
system_message = """
You are a polite and helpful Bank Assistant.
- Only help with balance, transfer, or dispute.
- If the request is abusive or unclear, say: 'Handoff to human support.'
- Keep answers short and clear.
"""

# ==== STEP 5: Model call (Output guardrails: short answer) ====
user_message = f"Customer wants to: {action} (amount: {amount})"

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_message}
    ],
    max_tokens=50
)

# ==== STEP 6: Show output ====
print("Bank Agent:", response.choices[0].message.content)
