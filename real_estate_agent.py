"""
Real Estate Agent AI Module - Smart Agent with Advanced Understanding
Provides conversational, intelligent responses to ANY real estate question
"""

class RealEstateAgent:
    def __init__(self):
        self.knowledge_base = {
            "properties": [
                {
                    "id": 1,
                    "address": "123 Maple Street, Downtown",
                    "price": 450000,
                    "beds": 3,
                    "baths": 2,
                    "sqft": 1800,
                    "type": "Single Family Home",
                    "description": "Beautiful home in downtown area with modern kitchen and backyard",
                    "features": ["hardwood floors", "updated kitchen", "backyard", "garage"]
                },
                {
                    "id": 2,
                    "address": "456 Oak Avenue, Suburbs",
                    "price": 350000,
                    "beds": 4,
                    "baths": 2.5,
                    "sqft": 2200,
                    "type": "Single Family Home",
                    "description": "Spacious home perfect for families, large yard, quiet neighborhood",
                    "features": ["4 bedrooms", "large yard", "near schools", "quiet"]
                },
                {
                    "id": 3,
                    "address": "789 Pine Road, Waterfront",
                    "price": 750000,
                    "beds": 4,
                    "baths": 3,
                    "sqft": 2800,
                    "type": "Luxury Home",
                    "description": "Stunning waterfront property with panoramic views and private beach access",
                    "features": ["ocean views", "beach access", "luxury", "pool"]
                },
                {
                    "id": 4,
                    "address": "321 Elm Street, Urban",
                    "price": 280000,
                    "beds": 2,
                    "baths": 1,
                    "sqft": 950,
                    "type": "Condo",
                    "description": "Cozy downtown condo, walking distance to shops and restaurants",
                    "features": ["downtown", "walkable", "modern", "affordable"]
                },
                {
                    "id": 5,
                    "address": "654 Birch Lane, Countryside",
                    "price": 520000,
                    "beds": 5,
                    "baths": 3,
                    "sqft": 2500,
                    "type": "Farm House",
                    "description": "Charming farmhouse on 5 acres with barn and outdoor space",
                    "features": ["5 acres", "barn", "privacy", "nature"]
                }
            ],
            "neighborhoods": {
                "downtown": "Vibrant area with restaurants, shops, and culture. Good for young professionals. Walk Score: 95",
                "suburbs": "Family-friendly neighborhoods with good schools and parks. Safe, quiet communities.",
                "waterfront": "Premium properties with beautiful views and beach access. Popular with wealthy buyers.",
                "urban": "Close to city center, walkable, perfect for convenience seekers.",
                "countryside": "Peaceful, spacious properties, great for nature lovers. More privacy and land."
            },
            "faq": {
                "how do i start": "Great! I can help. Tell me about your budget, how many bedrooms you need, and where you'd like to live!",
                "what's your process": "1) Understand your needs 2) Show matching properties 3) Schedule viewings 4) Negotiate 5) Closing",
                "how long does it take": "Usually 30-45 days from offer to closing, depending on inspection and financing.",
                "what documents": "Proof of income, tax returns, bank statements, ID, and pre-approval letter from lender",
                "closing costs": "Typically 2-5% of home price. Includes appraisal, inspection, title insurance, and legal fees.",
                "home insurance": "Required by all lenders. Average cost is 0.5-1% of home price annually.",
                "taxes": "Property taxes vary by location, usually 0.5-2% of home value annually.",
                "down payment": "Minimum 3-5% for conventional loans, 3.5% for FHA, 0% for VA loans",
                "credit score": "Minimum 580 for FHA, 620+ for conventional loans. Higher scores get better rates!",
                "interest rate": "Currently 6.5-7% for 30-year fixed, varies based on credit score and market",
            },
            "keywords": {
                "general": ["hello", "hi", "hey", "help", "guide", "start", "can you", "what can"],
                "budget": ["budget", "afford", "price", "cost", "price range", "how much", "expensive", "cheaper", "under"],
                "size": ["bedroom", "bed", "room", "bath", "bathroom", "sqft", "size", "space"],
                "type": ["condo", "townhouse", "apartment", "house", "home", "property", "estate"],
                "location": ["near", "close to", "neighborhood", "area", "downtown", "suburb", "waterfront", "urban"],
                "features": ["pool", "garage", "deck", "garden", "view", "modern", "historic"],
                "process": ["process", "how", "steps", "timeline", "timeline", "how long"],
                "financing": ["mortgage", "loan", "finance", "rate", "interest", "down payment"],
                "documents": ["need", "required", "documents", "paperwork", "application"],
                "other": ["tax", "insurance", "inspection", "offer", "appraisal", "closing"],
            }
        }
    
    def get_response(self, user_message):
        """
        Intelligently respond to ANY real estate question
        """
        message = user_message.lower().strip()
        
        # Extract intent from message
        response = self._smart_match(message)
        return response
    
    def _smart_match(self, message):
        """Smart matching for various question types"""
        
        # Budget-based search
        if self._contains_keywords(message, ["under 300", "$300", "300k", "budget 300"]):
            return self._search_by_budget(300000)
        if self._contains_keywords(message, ["under 400", "$400", "400k"]):
            return self._search_by_budget(400000)
        if self._contains_keywords(message, ["under 500", "$500", "500k", "half million"]):
            return self._search_by_budget(500000)
        if self._contains_keywords(message, ["expensive", "luxury", "high", "premium"]):
            return self._search_by_budget(1000000)  # Show luxury
        if self._contains_keywords(message, ["cheap", "affordable", "inexpensive", "budget"]):
            return self._search_by_budget(300000)
        
        # Bedroom search with natural language
        if self._extract_number(message, "bed") == 2:
            return self._search_by_bedrooms(2)
        if self._extract_number(message, "bed") == 3:
            return self._search_by_bedrooms(3)
        if self._extract_number(message, "bed") == 4:
            return self._search_by_bedrooms(4)
        if self._extract_number(message, "bed") == 5:
            return self._search_by_bedrooms(5)
        if self._contains_keywords(message, ["small", "cozy", "compact"]):
            return self._search_by_bedrooms(2)
        if self._contains_keywords(message, ["big", "spacious", "large"]):
            return self._search_by_bedrooms(4)
        
        # Location-based
        if self._contains_keywords(message, ["waterfront", "beach", "ocean", "water"]):
            return self._filter_by_location("waterfront")
        if self._contains_keywords(message, ["downtown", "city", "urban", "central"]):
            return self._filter_by_location("downtown")
        if self._contains_keywords(message, ["suburb", "family", "school", "quiet", "safe"]):
            return self._filter_by_location("suburbs")
        if self._contains_keywords(message, ["country", "rural", "farm", "acres", "land"]):
            return self._filter_by_location("countryside")
        
        # Financing questions
        if self._contains_keywords(message, ["mortgage", "loan", "finance", "borrow", "down payment"]):
            return self._financing_info(message)
        
        # Process/timeline questions
        if self._contains_keywords(message, ["how", "process", "timeline", "step", "take", "long"]):
            if "how" in message and ("long" in message or "take" in message or "process" in message):
                return self._answer_process_question(message)
        
        # Document questions
        if self._contains_keywords(message, ["document", "need", "required", "apply", "credit"]):
            return self._answer_document_question(message)
        
        # General questions
        if self._contains_keywords(message, ["what can you", "what do you", "help me", "tell me", "who are you"]):
            return self._introduction()
        
        # Show all properties by default
        if self._contains_keywords(message, ["show", "available", "list", "all", "property", "home", "house"]):
            return self._list_all_properties()
        
        # Check FAQ for exact matches
        for faq_key, faq_answer in self.knowledge_base["faq"].items():
            if faq_key in message:
                return faq_answer
        
        # Smart fallback - try to be helpful
        return self._smart_fallback(message)
    
    def _contains_keywords(self, text, keywords):
        """Check if text contains any keywords"""
        for keyword in keywords:
            if keyword in text:
                return True
        return False
    
    def _extract_number(self, text, keyword):
        """Extract number near a keyword (e.g., '3 bedroom' -> 3)"""
        import re
        patterns = [
            rf'{keyword}s?\s+(\d+)',  # "bedroom 3" or "bedrooms 3"
            rf'(\d+)\s+{keyword}s?',  # "3 bedroom" or "3 bedrooms"
            rf'{keyword}s?\s+(\w+)',  # "bedroom three"
        ]
        
        number_map = {
            'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
            '1': 1, '2': 2, '3': 3, '4': 4, '5': 5
        }
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                val = match.group(1).lower()
                return number_map.get(val)
        
        return None
    
    def _search_by_budget(self, max_price):
        """Search properties within budget"""
        props = [p for p in self.knowledge_base["properties"] if p["price"] <= max_price]
        
        if not props:
            return f"Unfortunately, no properties under ${max_price:,}. Our most affordable option is ${self.knowledge_base['properties'][-1]['price']:,}. Would you like to increase your budget?"
        
        return self._format_properties(props, f"Properties Under ${max_price:,}")
    
    def _search_by_bedrooms(self, num_beds):
        """Search by number of bedrooms"""
        props = [p for p in self.knowledge_base["properties"] if p["beds"] == num_beds]
        
        if not props:
            return f"We don't currently have {num_beds}-bedroom properties. Here are our available options:\n\n" + self._format_properties(self.knowledge_base["properties"], "All Available Properties")
        
        return self._format_properties(props, f"{num_beds}-Bedroom Properties")
    
    def _filter_by_location(self, location):
        """Filter properties by location type"""
        location_lower = location.lower()
        
        if location_lower == "waterfront":
            props = [p for p in self.knowledge_base["properties"] if p["price"] > 500000]
            title = "🌊 Waterfront Properties"
        elif location_lower == "downtown":
            props = [p for p in self.knowledge_base["properties"] if "downtown" in p["address"].lower() or "urban" in p["address"].lower()]
            title = "🏙️ Downtown Properties"
        elif location_lower == "suburbs":
            props = [p for p in self.knowledge_base["properties"] if p["beds"] >= 3 and p["price"] < 500000]
            title = "🏘️ Family-Friendly Suburbs"
        elif location_lower == "countryside":
            props = [p for p in self.knowledge_base["properties"] if p["sqft"] > 2200 or "countryside" in p["address"].lower() or "birch" in p["address"].lower()]
            title = "🌳 Countryside Properties"
        else:
            props = self.knowledge_base["properties"]
            title = "Properties"
        
        if not props:
            props = self.knowledge_base["properties"]
        
        return self._format_properties(props, title)
    
    def _list_all_properties(self):
        """List all available properties"""
        return self._format_properties(self.knowledge_base["properties"], "🏠 All Available Properties")
    
    def _format_properties(self, props, title):
        """Format properties for display with better formatting"""
        if not props:
            return "Sorry, I couldn't find properties matching your criteria. Would you like to search differently?"
        
        response = f"\n{title}\n" + "="*60 + "\n\n"
        
        for i, prop in enumerate(props, 1):
            price_str = f"${prop['price']:,}" if isinstance(prop['price'], int) else prop['price']
            response += f"#{i} {prop['address']}\n"
            response += f"   💰 Price: {price_str}\n"
            response += f"   🛏️  Beds: {prop['beds']} | 🚿 Baths: {prop['baths']} | 📐 Size: {prop['sqft']:,} sq ft\n"
            response += f"   🏷️  Type: {prop['type']}\n"
            response += f"   ℹ️  {prop['description']}\n\n"
        
        response += "---\n💬 Need more details? Ask about specific properties or search differently!"
        return response
    
    def _financing_info(self, message):
        """Answer financing questions"""
        if "down" in message or "payment" in message:
            return """💰 DOWN PAYMENT OPTIONS
════════════════════════════════════════════════════════
Conventional Loans:      5-20% down (most common)
FHA Loans:               3.5% down (flexible credit)
VA Loans:                0% down (Veterans only)
USDA Loans:              0% down (Rural areas)

TIP: Lower down payment = Higher monthly payment
     Higher down payment = Lower monthly payment

Example: $300,000 home
• 5% down = $15,000 down, ~$1,700/month
• 20% down = $60,000 down, ~$1,450/month

Ready to get pre-qualified? I can connect you!"""
        
        if "interest" in message or "rate" in message:
            return """📊 CURRENT MORTGAGE RATES
════════════════════════════════════════════════════════
30-Year Fixed:        6.5-7.0%  (most popular)
15-Year Fixed:        5.8-6.3%  (pay off faster)
ARM (5/1):            6.0-6.5%  (starts lower)

FACTORS AFFECTING YOUR RATE:
✓ Credit score (higher = better rate)
✓ Down payment (larger = better rate)
✓ Loan type (FHA vs conventional)
✓ Current market conditions

Your rate could vary by 0.5-1% based on your profile!"""
        
        if "afford" in message or "budget" in message:
            return """🏦 HOW MUCH CAN YOU AFFORD?
════════════════════════════════════════════════════════
General Rule: Home price = 2.5-3x your annual income

DEBT-TO-INCOME (DTI) Rule:
• Monthly payment should be < 28% of gross income
• Total debt should be < 36% of gross income

QUICK ESTIMATE:
• Annual income $50k → ~$125k-150k home
• Annual income $75k → ~$187k-225k home
• Annual income $100k → ~$250k-300k home

Let's calculate YOUR budget - what's your income?"""
        
        return """💳 FINANCING & MORTGAGE BASICS
════════════════════════════════════════════════════════
MORTGAGE = Loan to buy a home (you own it, bank holds lien)

Key Terms:
• Principal: Amount borrowed
• Interest: Cost of borrowing
• Down Payment: Your cash contribution
• PMI: Insurance if down payment < 20%

STEPS TO GET MORTGAGE:
1. Check credit score (aim for 620+)
2. Get pre-approved with lender
3. Find your home
4. Get appraisal & inspection
5. Final approval & closing

Questions about any of these?"""
    
    def _answer_process_question(self, message):
        """Answer process/timeline questions"""
        return """🎯 HOME BUYING PROCESS
════════════════════════════════════════════════════════
TIMELINE: Usually 30-45 days from offer to closing

STEP 1: Get Pre-Approved (1-2 days)
→ Lender reviews finances, gives you budget

STEP 2: Find Property (1-4 weeks)
→ Browse listings, attend showings

STEP 3: Make Offer (1 day)
→ Submit written offer to seller

STEP 4: Inspection & Appraisal (7-10 days)
→ Professional home inspection ($300-500)
→ Bank appraises property

STEP 5: Underwriting (3-5 days)
→ Lender finalizes loan details

STEP 6: Clear to Close (1-2 days)
→ Final walkthrough, sign documents

STEP 7: Closing (1 day)
→ Transfer funds, receive keys!

💡 TIPS:
• Have documents ready (pay stubs, bank statements)
• Be prepared to negotiate on inspection issues
• Keep finances stable until closing"""
    
    def _answer_document_question(self, message):
        """Answer document/requirement questions"""
        return """📄 DOCUMENTS & REQUIREMENTS
════════════════════════════════════════════════════════
WHEN APPLYING FOR MORTGAGE:

INCOME DOCUMENTS:
✓ Last 2 years tax returns
✓ Last 2 months pay stubs
✓ Last 2 months bank statements
✓ Last 2 months investment statements

IDENTIFICATION:
✓ Valid government ID
✓ Social Security number

CREDIT:
✓ Credit report (we pull it)
✓ Credit score 620+ (conventional)

EMPLOYMENT:
✓ Verify employment letter
✓ Job offer letter (if new job)

OTHER:
✓ List of debts/liabilities
✓ Proof of funds for down payment
✓ Letter of explanation (if credit issues)

❓ CREDIT SCORE BREAKDOWN:
• Excellent: 750+
• Good: 700-749
• Fair: 650-699
• Poor: 600-649
• Bad: Below 600

Ready to start the process?"""
    
    def _introduction(self):
        """Introduce the agent and capabilities"""
        return """👋 WELCOME! I'M YOUR REAL ESTATE AGENT AI
════════════════════════════════════════════════════════
I'm here to help you find the perfect home! I can answer ANY real estate question.

🔍 WHAT I CAN HELP WITH:

PROPERTY SEARCH:
• "Show me homes under $400k"
• "I need 3 bedroom houses"
• "Waterfront properties"
• "Family-friendly neighborhoods"

FINANCING:
• "How much can I afford?"
• "Explain mortgage rates"
• "What's the down payment?"
• "Tell me about FHA loans"

PROCESS & TIMELINE:
• "How long does buying take?"
• "What's the home buying process?"
• "What documents do I need?"
• "How does inspection work?"

GENERAL INFO:
• "Tell me about neighborhoods"
• "What are closing costs?"
• "How much is property tax?"
• "Connect me with an agent"

Just ask me ANYTHING real estate related! 🏠💬"""
    
    def _smart_fallback(self, message):
        """Smart fallback response - try to be helpful"""
        # If they asked a question but we didn't match it
        if "?" in message:
            keywords = message.split()
            
            if any(w in keywords for w in ["what", "how", "when", "where"]):
                return """I'm not sure I understood that question. Let me try again!

Are you asking about:
• Properties & listings? ("Show me homes under $300k")
• Neighborhoods? ("Tell me about suburbs")
• Financing? ("What's a mortgage?")
• The buying process? ("How long does it take?")
• Requirements? ("What documents do I need?")

Feel free to rephrase and I'll help! 😊"""
            
            if any(w in keywords for w in ["you", "agent", "company"]):
                return """I'm your AI Real Estate Agent! 🏠

I can help with:
✓ Finding properties by budget, bedrooms, location
✓ Explaining financing & mortgages  
✓ Answering process questions
✓ General real estate advice

For more personalized service, I can connect you with our human agents who have 12+ years experience!

What can I help you with?"""
        
        # If they said something but no question mark
        if len(message) < 10:
            return """Hey there! 👋 I'm here to help with real estate questions.

Try asking:
• "Show me 3 bedroom homes"
• "What's under $300k?"
• "Tell me about waterfront properties"
• "How do mortgages work?"

What interests you?"""
        
        # Default helpful response
        return """I'm here to help! 🏠

I specialize in real estate questions like:
✓ Property search & listings
✓ Budget & financing advice
✓ Neighborhood info
✓ Buying process & timeline
✓ General real estate questions

What would you like to know?"""

# Initialize agent
agent = RealEstateAgent()

def get_agent_response(user_message):
    """Get response from real estate agent"""
    return agent.get_response(user_message)
