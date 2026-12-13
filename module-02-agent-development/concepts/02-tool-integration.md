# Tool Integration

> Module 02: Agent Development — exam weight 15%.

### 2.1 Understanding Tool Integration

**Tools** extend agent capabilities by connecting to external systems, APIs, and functions.

**Common Tool Categories:**

| Category | Examples | Use Cases |
|----------|----------|-----------|
| **Search** | Web search, document search | Information retrieval |
| **Computation** | Calculator, code execution | Mathematical operations |
| **Data Access** | Database queries, API calls | Retrieve structured data |
| **Actions** | Send email, create ticket | Perform operations |
| **Multimodal** | Image generation, speech-to-text | Handle non-text data |

### 2.2 Defining Custom Tools

**LangChain Tool Definition:**

```python
from langchain.tools import Tool
from langchain.pydantic_v1 import BaseModel, Field
import requests

# Method 1: Simple function wrapper
def get_weather(location: str) -> str:
    """Get current weather for a location"""
    try:
        # Call weather API
        response = requests.get(
            f"https://api.weather.com/v1/current",
            params={"location": location, "api_key": "your-key"},
            timeout=5
        )
        response.raise_for_status()
        data = response.json()
        return f"Weather in {location}: {data['temperature']}°F, {data['conditions']}"
    except requests.RequestException as e:
        return f"Error fetching weather: {str(e)}"

weather_tool = Tool(
    name="get_weather",
    func=get_weather,
    description="Get current weather for a location. Input should be a city name."
)

# Method 2: Structured tool with Pydantic
class WeatherInput(BaseModel):
    location: str = Field(description="City name or zip code")
    units: str = Field(default="fahrenheit", description="Temperature units: fahrenheit or celsius")

class WeatherTool(BaseTool):
    name = "weather_lookup"
    description = "Get current weather conditions for a location"
    args_schema = WeatherInput
    
    def _run(self, location: str, units: str = "fahrenheit") -> str:
        """Execute the tool"""
        try:
            response = requests.get(
                "https://api.weather.com/v1/current",
                params={"location": location, "units": units, "api_key": "your-key"},
                timeout=5
            )
            response.raise_for_status()
            data = response.json()
            return f"Temperature: {data['temp']}°{units[0].upper()}, Conditions: {data['conditions']}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def _arun(self, location: str, units: str = "fahrenheit") -> str:
        """Async version"""
        # Implement async version for better performance
        raise NotImplementedError("Async not implemented")
```

### 2.3 Tool Integration with Agents

**Creating an Agent with Tools:**

```python
from langchain.agents import create_react_agent, AgentExecutor
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain.tools import Tool

# Define multiple tools
def search_documents(query: str) -> str:
    """Search internal documentation"""
    # Implementation
    return f"Found documents about: {query}"

def create_ticket(description: str) -> str:
    """Create a support ticket"""
    # Implementation
    ticket_id = "TICK-12345"
    return f"Created ticket {ticket_id}: {description}"

def check_system_status(system: str) -> str:
    """Check if a system is operational"""
    # Implementation
    return f"System {system} is operational"

# Create tool list
tools = [
    Tool(
        name="search_docs",
        func=search_documents,
        description="Search internal documentation. Input: search query"
    ),
    Tool(
        name="create_ticket",
        func=create_ticket,
        description="Create a support ticket. Input: issue description"
    ),
    Tool(
        name="check_status",
        func=check_system_status,
        description="Check system status. Input: system name"
    )
]

# Initialize NVIDIA LLM
llm = ChatNVIDIA(
    model="meta/llama-3.1-70b-instruct",
    nvidia_api_key="your-api-key",
    temperature=0.7
)

# Create agent
from langchain import hub
react_prompt = hub.pull("hwchase17/react")

agent = create_react_agent(llm, tools, react_prompt)

# Create executor with error handling
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=5,
    max_execution_time=30,  # Timeout after 30 seconds
    handle_parsing_errors=True,
    return_intermediate_steps=True
)

# Execute
result = agent_executor.invoke({
    "input": "Check if the payment system is working, and if not, create a ticket"
})

print(result["output"])
print(f"Steps taken: {len(result['intermediate_steps'])}")
```

### 2.4 API Integration Best Practices

**Robust API Tool Implementation:**

```python
import requests
from typing import Optional, Dict, Any
import logging
from functools import wraps
import time

logger = logging.getLogger(__name__)

class APITool:
    """Base class for API-based tools with error handling"""
    
    def __init__(self, base_url: str, api_key: str, timeout: int = 10):
        self.base_url = base_url
        self.api_key = api_key
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {api_key}"})
    
    def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        params: Optional[Dict] = None,
        json_data: Optional[Dict] = None,
        retries: int = 3
    ) -> Dict[Any, Any]:
        """Make HTTP request with retry logic"""
        url = f"{self.base_url}/{endpoint}"
        
        for attempt in range(retries):
            try:
                response = self.session.request(
                    method=method,
                    url=url,
                    params=params,
                    json=json_data,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response.json()
                
            except requests.exceptions.Timeout:
                logger.warning(f"Request timeout (attempt {attempt + 1}/{retries})")
                if attempt == retries - 1:
                    raise
                time.sleep(2 ** attempt)  # Exponential backoff
                
            except requests.exceptions.HTTPError as e:
                if e.response.status_code >= 500:
                    # Server error - retry
                    logger.warning(f"Server error {e.response.status_code} (attempt {attempt + 1}/{retries})")
                    if attempt == retries - 1:
                        raise
                    time.sleep(2 ** attempt)
                else:
                    # Client error - don't retry
                    logger.error(f"Client error: {e.response.status_code}")
                    raise
                    
            except requests.exceptions.RequestException as e:
                logger.error(f"Request failed: {str(e)}")
                if attempt == retries - 1:
                    raise
                time.sleep(2 ** attempt)
        
        raise Exception("Max retries exceeded")

# Example: CRM API Tool
class CRMTool(APITool):
    """Tool for interacting with CRM system"""
    
    def get_customer_info(self, customer_id: str) -> str:
        """Retrieve customer information"""
        try:
            data = self._make_request("GET", f"customers/{customer_id}")
            return f"Customer: {data['name']}, Status: {data['status']}, Tier: {data['tier']}"
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                return f"Customer {customer_id} not found"
            return f"Error retrieving customer: {str(e)}"
        except Exception as e:
            return f"Unexpected error: {str(e)}"
    
    def create_case(self, customer_id: str, description: str, priority: str = "medium") -> str:
        """Create a support case"""
        try:
            data = self._make_request(
                "POST",
                "cases",
                json_data={
                    "customer_id": customer_id,
                    "description": description,
                    "priority": priority
                }
            )
            return f"Created case {data['case_id']} with priority {priority}"
        except Exception as e:
            return f"Failed to create case: {str(e)}"

# Use with agent
crm = CRMTool(base_url="https://api.crm.com/v1", api_key="your-key")

crm_tools = [
    Tool(
        name="get_customer",
        func=crm.get_customer_info,
        description="Get customer information. Input: customer_id"
    ),
    Tool(
        name="create_case",
        func=lambda desc: crm.create_case("CUST-123", desc),
        description="Create support case. Input: issue description"
    )
]
```

> 📝 **EXAM TIP**
> 
> API integration is a common exam topic. Understand retry logic, timeout handling, and error responses. Know when to retry (5xx errors, timeouts) vs. when not to (4xx errors).


### 2.5 Multimodal Tool Integration

**Integrating Vision and Audio Models:**

```python
from langchain.tools import Tool
from langchain_nvidia_ai_endpoints import ChatNVIDIA
import base64
from PIL import Image
import io

class MultimodalTools:
    """Tools for handling images and audio"""
    
    def __init__(self, nvidia_api_key: str):
        self.api_key = nvidia_api_key
        # Initialize vision model
        self.vision_llm = ChatNVIDIA(
            model="microsoft/phi-3-vision-128k-instruct",
            nvidia_api_key=nvidia_api_key
        )
    
    def analyze_image(self, image_path: str, question: str) -> str:
        """Analyze an image and answer questions about it"""
        try:
            # Load and encode image
            with open(image_path, "rb") as f:
                image_data = base64.b64encode(f.read()).decode()
            
            # Create multimodal prompt
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": question},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}}
                    ]
                }
            ]
            
            response = self.vision_llm.invoke(messages)
            return response.content
            
        except FileNotFoundError:
            return f"Image file not found: {image_path}"
        except Exception as e:
            return f"Error analyzing image: {str(e)}"
    
    def generate_image_description(self, image_path: str) -> str:
        """Generate a detailed description of an image"""
        return self.analyze_image(
            image_path,
            "Provide a detailed description of this image, including objects, people, setting, and any text visible."
        )
    
    def extract_text_from_image(self, image_path: str) -> str:
        """Extract text from an image (OCR)"""
        return self.analyze_image(
            image_path,
            "Extract all text visible in this image. Return only the text, maintaining the original layout."
        )

# Create tools
multimodal = MultimodalTools(nvidia_api_key="your-key")

vision_tools = [
    Tool(
        name="analyze_image",
        func=lambda path: multimodal.analyze_image(path, "What is in this image?"),
        description="Analyze an image. Input: image file path"
    ),
    Tool(
        name="extract_text",
        func=multimodal.extract_text_from_image,
        description="Extract text from an image. Input: image file path"
    )
]

# Use in agent
from langchain.agents import create_react_agent, AgentExecutor

llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")
agent = create_react_agent(llm, vision_tools, react_prompt)
executor = AgentExecutor(agent=agent, tools=vision_tools, verbose=True)

result = executor.invoke({
    "input": "Analyze the screenshot at /path/to/error_screenshot.png and tell me what error is shown"
})
```

---
