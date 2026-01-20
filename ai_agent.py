"""
AI-Powered Real Estate Agent - Uses ChatGPT/OpenAI
Acts like ChatGPT/Gemini but specialized for real estate
"""

import os
from dotenv import load_dotenv

load_dotenv()

class AIRealEstateAgent:
    def __init__(self):
        """Initialize the AI agent with OpenAI"""
        self.api_key = os.getenv('OPENAI_API_KEY')
        
        # Try to import OpenAI - show helpful message if not installed
        try:
            from openai import OpenAI
            self.client = OpenAI(api_key=self.api_key)
            self.use_ai = self.api_key and self.api_key != "sk-proj-YOUR_KEY_HERE"
        except ImportError:
            print("⚠️  OpenAI library not installed. Install with: pip install openai")
            self.use_ai = False
        
        # System prompt - tells ChatGPT to act as a real estate agent
        self.system_prompt = """You are an expert Real Estate Agent AI assistant. You help people with:
- Finding homes and properties
- Understanding mortgages and financing
- Explaining the home buying process
- Providing neighborhood information
- Answering real estate questions

You should:
1. Be conversational and friendly like ChatGPT
2. Provide detailed, accurate information
3. Ask clarifying questions when needed
4. Suggest relevant properties or information
5. Explain concepts clearly
6. Be helpful and professional

Available Properties in Our Database:
1. 123 Maple Street, Downtown - $450,000 - 3 bed, 2 bath, 1,800 sq ft
2. 456 Oak Avenue, Suburbs - $350,000 - 4 bed, 2.5 bath, 2,200 sq ft  
3. 789 Pine Road, Waterfront - $750,000 - 4 bed, 3 bath, 2,800 sq ft
4. 321 Elm Street, Urban - $280,000 - 2 bed, 1 bath, 950 sq ft
5. 654 Birch Lane, Countryside - $520,000 - 5 bed, 3 bath, 2,500 sq ft

When the user asks about properties, reference these listings.
Be natural and conversational - respond like a real person, not a list."""
    
    def get_response(self, user_message):
        """
        Get AI response using ChatGPT
        Falls back to keyword-based if API not available
        """
        if not self.use_ai:
            return self._get_fallback_response(user_message)
        
        try:
            # Call OpenAI ChatGPT API
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            # If API call fails, use fallback
            print(f"⚠️  AI API Error: {str(e)}")
            return self._get_fallback_response(user_message)
    
    def _get_fallback_response(self, user_message):
        """Fallback response when AI is not available"""
        message = user_message.lower().strip()
        
        # Property search
        if any(word in message for word in ["show", "list", "properties", "homes", "houses"]):
            return """🏠 Here are our available properties:

1. **123 Maple Street, Downtown** - $450,000
   3 bed, 2 bath, 1,800 sq ft | Modern kitchen, backyard

2. **456 Oak Avenue, Suburbs** - $350,000
   4 bed, 2.5 bath, 2,200 sq ft | Family-friendly, large yard

3. **789 Pine Road, Waterfront** - $750,000
   4 bed, 3 bath, 2,800 sq ft | Ocean views, beach access

4. **321 Elm Street, Urban** - $280,000
   2 bed, 1 bath, 950 sq ft | Downtown, walkable

5. **654 Birch Lane, Countryside** - $520,000
   5 bed, 3 bath, 2,500 sq ft | 5 acres, barn

Which property interests you?"""
        
        if any(word in message for word in ["budget", "afford", "price", "cost", "how much"]):
            return """💰 Budget & Pricing Help:

**General Rule of Thumb:**
- Home price = 2.5-3x annual income
- Monthly payment should be < 28% of gross income

**Our Properties by Price:**
- Budget: $280k - $350k (2-4 bedrooms)
- Mid-range: $450k - $520k (3-5 bedrooms)
- Luxury: $750k+ (Waterfront, premium locations)

**Down Payment Options:**
- 3% down (FHA loans)
- 5% down (conventional)
- 10-20% down (traditional)
- 0% down (VA loans)

What's your budget?"""
        
        if any(word in message for word in ["mortgage", "loan", "finance", "rate", "interest"]):
            return """💳 Mortgage & Financing Info:

**Current Average Rates:**
- 30-year Fixed: 6.5-7.0%
- 15-year Fixed: 5.8-6.3%

**Loan Types:**
- Conventional (5-20% down)
- FHA (3.5% down, flexible credit)
- VA (0% down, veterans)
- USDA (0% down, rural areas)

**Your Rate Depends On:**
✓ Credit score (higher = better rate)
✓ Down payment (larger = better rate)
✓ Loan type
✓ Current market

Want to get pre-approved?"""
        
        if any(word in message for word in ["process", "how", "steps", "timeline", "buying"]):
            return """🎯 Home Buying Process (30-45 days):

**Step 1:** Get Pre-Approved (1-2 days)
→ Show lender you're serious, get your budget

**Step 2:** Find Your Home (1-4 weeks)
→ Browse, tour, find the one!

**Step 3:** Make an Offer (1 day)
→ Submit written offer to seller

**Step 4:** Inspection & Appraisal (7-10 days)
→ Professional inspection, bank appraises

**Step 5:** Underwriting (3-5 days)
→ Lender finalizes loan

**Step 6:** Clear to Close (1-2 days)
→ Final walkthrough & document review

**Step 7:** Closing (1 day)
→ Sign, transfer funds, get keys! 🎉

Any questions about the process?"""
        
        # Default helpful response
        return """👋 Hi! I'm your AI Real Estate Agent - powered by ChatGPT technology.

I can help you with:
✅ Finding the perfect home
✅ Understanding mortgages & financing
✅ Explaining the buying process
✅ Answering real estate questions
✅ Providing neighborhood info

Try asking me:
- "Show me 3 bedroom homes"
- "What's under $400k?"
- "How much can I afford?"
- "How does the buying process work?"
- "Tell me about mortgages"

What would you like to know? 🏠"""


# Initialize agent
agent = AIRealEstateAgent()

def get_ai_agent_response(user_message):
    """Get response from AI real estate agent"""
    return agent.get_response(user_message)
