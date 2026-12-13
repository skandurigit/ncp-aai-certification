# Conversation Flows

> Module 02: Agent Development — exam weight 15%.

### 5.1 Conversation State Management

**Managing Multi-Turn Conversations:**

```python
from langchain.memory import ConversationBufferMemory, ConversationSummaryMemory
from langchain.chains import ConversationChain
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# Method 1: Buffer Memory (keep all messages)
memory_buffer = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# Method 2: Summary Memory (summarize old messages)
llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")
memory_summary = ConversationSummaryMemory(
    llm=llm,
    memory_key="chat_history",
    return_messages=True
)

# Create conversation chain
conversation = ConversationChain(
    llm=llm,
    memory=memory_buffer,
    verbose=True
)

# Multi-turn conversation
response1 = conversation.predict(input="My name is Alice")
# "Nice to meet you, Alice!"

response2 = conversation.predict(input="What's my name?")
# "Your name is Alice"

response3 = conversation.predict(input="I work in healthcare")
# "That's interesting, Alice. Healthcare is an important field."

# Memory persists context across turns
print(memory_buffer.load_memory_variables({}))
```

### 5.2 Context-Aware Routing

**Route conversations based on context:**

```python
from typing import Dict, Any
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

class ContextAwareAgent:
    """Agent that routes based on conversation context"""
    
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools
        self.conversation_history = []
        self.user_profile = {}
    
    def process_message(self, message: str) -> str:
        """Process message with context awareness"""
        
        # Update context
        self.conversation_history.append({"role": "user", "content": message})
        
        # Analyze context
        context = self._analyze_context()
        
        # Route based on context
        if context["intent"] == "technical_support":
            response = self._handle_technical_support(message, context)
        elif context["intent"] == "general_inquiry":
            response = self._handle_general_inquiry(message, context)
        elif context["intent"] == "escalation":
            response = self._handle_escalation(message, context)
        else:
            response = self._handle_default(message, context)
        
        # Update history
        self.conversation_history.append({"role": "assistant", "content": response})
        
        return response
    
    def _analyze_context(self) -> Dict[str, Any]:
        """Analyze conversation context"""
        # Get recent messages
        recent = self.conversation_history[-5:]
        
        # Detect intent
        intent_prompt = f"""
        Analyze this conversation and determine the user's intent:
        {recent}
        
        Intent categories: technical_support, general_inquiry, escalation, other
        Intent:
        """
        
        intent_response = self.llm.invoke(intent_prompt)
        intent = intent_response.content.strip().lower()
        
        # Detect sentiment
        sentiment_prompt = f"""
        Analyze the sentiment of this message: {recent[-1]['content']}
        Sentiment (positive/neutral/negative):
        """
        
        sentiment_response = self.llm.invoke(sentiment_prompt)
        sentiment = sentiment_response.content.strip().lower()
        
        return {
            "intent": intent,
            "sentiment": sentiment,
            "turn_count": len(self.conversation_history) // 2,
            "user_profile": self.user_profile
        }
    
    def _handle_technical_support(self, message: str, context: Dict) -> str:
        """Handle technical support queries"""
        # Use specialized technical agent
        tech_agent = create_react_agent(self.llm, self.tools, tech_prompt)
        executor = AgentExecutor(agent=tech_agent, tools=self.tools)
        result = executor.invoke({"input": message})
        return result["output"]
    
    def _handle_escalation(self, message: str, context: Dict) -> str:
        """Handle escalation to human"""
        return """I understand this is frustrating. Let me connect you with a human specialist 
who can better assist you. Please hold for a moment."""
```

### 5.3 Adaptive Response Generation

**Adapt responses based on user preferences:**

```python
class AdaptiveAgent:
    """Agent that adapts to user preferences"""
    
    def __init__(self, llm):
        self.llm = llm
        self.user_preferences = {
            "verbosity": "medium",  # low, medium, high
            "technical_level": "intermediate",  # beginner, intermediate, expert
            "format": "conversational"  # conversational, formal, concise
        }
    
    def generate_response(self, query: str) -> str:
        """Generate response adapted to user preferences"""
        
        # Build adaptive prompt
        prompt = self._build_adaptive_prompt(query)
        
        # Generate response
        response = self.llm.invoke(prompt)
        
        return response.content
    
    def _build_adaptive_prompt(self, query: str) -> str:
        """Build prompt based on user preferences"""
        
        # Verbosity instructions
        verbosity_map = {
            "low": "Be extremely concise. Use 1-2 sentences maximum.",
            "medium": "Provide a balanced response with key points.",
            "high": "Provide a detailed, comprehensive explanation."
        }
        
        # Technical level instructions
        technical_map = {
            "beginner": "Explain in simple terms, avoid jargon.",
            "intermediate": "Use technical terms but explain them.",
            "expert": "Use technical terminology freely, assume deep knowledge."
        }
        
        # Format instructions
        format_map = {
            "conversational": "Use a friendly, conversational tone.",
            "formal": "Use professional, formal language.",
            "concise": "Use bullet points and short sentences."
        }
        
        prompt = f"""
{verbosity_map[self.user_preferences['verbosity']]}
{technical_map[self.user_preferences['technical_level']]}
{format_map[self.user_preferences['format']]}

User Query: {query}

Response:
"""
        
        return prompt
    
    def update_preferences(self, feedback: Dict[str, str]):
        """Update preferences based on user feedback"""
        if "too_long" in feedback:
            self.user_preferences["verbosity"] = "low"
        elif "too_short" in feedback:
            self.user_preferences["verbosity"] = "high"
        
        if "too_technical" in feedback:
            self.user_preferences["technical_level"] = "beginner"
        elif "too_simple" in feedback:
            self.user_preferences["technical_level"] = "expert"

# Usage
agent = AdaptiveAgent(llm)

# Initial response
response1 = agent.generate_response("Explain machine learning")

# User provides feedback
agent.update_preferences({"too_technical": True})

# Adapted response
response2 = agent.generate_response("Explain machine learning")
# Now uses simpler language
```


---
