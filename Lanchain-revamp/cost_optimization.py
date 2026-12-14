"""
Three things which we can implement to reduce and optimize the cost :
Cost Optimization Patterns
Reducing LLM costs in production
1)Model Routing => Route requests to right model to save cost 
2) Caching embeddings => so same data dont need to be embedded again n aagain to save cost
3) Token budgeting => limit user to use certain tokens so dont over use llm ..according to allowed requests of use  -> estimated tokens allowed only 
"""

import hashlib
import json
from typing import Optional, Callable
from functools import lru_cache
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langsmith import traceable
from dotenv import load_dotenv

load_dotenv()


#  === Model Routing ===
# +++ Model Routing => route equest to right model +++


class ModelRouter:
    def __init__(self):
        # Ultra-fast model for classification
        self.classifier_model = ChatGroq(model="openai/gpt-oss-20b")
        self.cheap_model = ChatGroq(model="openai/gpt-oss-20b")
        # High-capacity reasoning model for complex requests
        self.expensive_model = ChatGroq(model="openai/gpt-oss-120b")

    def classify_complexity(self, query:str)->str:
        # classify model complexity based on query and return query complexity
        promptTemplate=ChatPromptTemplate.from_template(
                          """
        Classify this query's complexity as 'simple' or 'complex'.

        Simple: Basic facts, short answers, simple calculations
        Complex: Analysis, reasoning, creative tasks, multi-step problems

        Query: {query}

        Respond with only: simple or complex
        """
        )
        response=self.classifier_model.invoke(promptTemplate.format(query=query))
        return response.content.strip().lower()
    
    @traceable(name="routed_query")# =>  #Langsmith checking debugging helper
    def invoke(self, query:str)-> tuple[str, str, float]:
        complexity_level=self.classify_complexity(query)

        if complexity_level == "simple":
            model=self.cheap_model
            model_name="gpt-3.5-turbo"
            cost_per_1k=0.02
        else:
            model=self.expensive_model
            model_name="gpt-4"
            cost_per_1k=0.06

        response=model.invoke(query)
        usage=response.usage_metadata
        print(usage)
        token_count=len(query.strip()) * 1.3
        estimated_cost=(token_count/1000) * cost_per_1k

        return response.content, model_name, estimated_cost
    
def demonstrate_model_routing():
    """Demonstrate model routing."""

    router = ModelRouter()

    queries = [
        "What is 2 + 2?",  # Simple
        "Analyze the economic implications of AI on the job market.",  # Complex
        "What color is the sky?",  # Simple
    ]

    print("Model Routing Demo:\n")

    total_cost = 0
    for query in queries:
        result, model, cost = router.invoke(query)
        total_cost += cost
        print(f"Query: {query[:50]}...")
        print(f"  Model: {model}")
        print(f"  Est. Cost: ${cost:.6f}")
        print(f"  Response: {result[:50]}...")

    print(f"\nTotal Estimated Cost: ${total_cost:.6f}")

    # token budget objective is to wrap llm in an budgeting system so noone can send large prompts consuming large requources behing against his plan 

class TokenBudget:
    def __init__(self, max_tokens_per_req:int=400):
        self.max_tokens_per_request=max_tokens_per_req
        self.usage={
            "input_tokens":0,
            "outpute_tokens":0,
            "no_of_requests":0
        }
    def estimate_tokens(self, text:str)->int:
        """Rough token estimation (actual would use tiktoken)."""
        return int(len(text.split())*1.3)
    
    def check_budget(self, text:str)->tuple[bool, int]:
        # check request is in budget or not 
        tokens_needed=self.estimate_tokens(text)
        return tokens_needed <= self.max_tokens_per_request, tokens_needed
         
    def record_usage(self, input_tokens:int, output_tokens:int):
        self.usage["input_tokens"]+=input_tokens
        self.usage["outpute_tokens"]+=output_tokens
        self.usage["no_of_requests"]+=1

    def get_stats(self)->dict:
        return {
            # unpacking dictionary value copied in new dict 
            **self.usage,
            "total_tokens": self.usage["input_tokens"] + self.usage["outpute_tokens"],
            "average_tokens_per_req":self.usage["input_tokens"]+ self.usage["outpute_tokens"]/self.usage["no_of_requests"] if self.usage["no_of_requests"]>0 else 0

        }
    
# making budgeted llm to use class of token budget 

class BudgetedLLM:
    def __init__(self, max_tokens):
        self.llm=ChatGroq(model="openai/gpt-oss-20b")
        self.budget=TokenBudget(max_tokens_per_req=max_tokens)

    def invoke(self, query:str):
        within_budget, tokens_needed=self.budget.check_budget(query)
        if not within_budget:
            raise ValueError(f"Request exceeds token" budget: {tokens_needed} tokens needed, max allowed is {self.budget.max_tokens_per_request}.")
                             
        # execute 
        response=self.llm.invoke(query)
        result=response.content 

        # usage details
        output_tokens=self.budget.estimate_tokens(result)
        self.budget.record_usage(tokens, output_tokens)

        retur result

    def get_stats(self) -> dict:
        return self.budget.get_stats()

def demo_token_budgeting():
    """Demonstrate token budgeting."""

    llm = BudgetedLLM(max_tokens=100)

    queries = [ 
        "What is AI?",  # Within budget
        "Explain " + "very " * 100 + "complex topic",  # Over budget
    ]

    print("\nToken Budgeting Demo:\n")

    for query in queries:
        try:
            result = llm.invoke(query)
            print(f"✅ {query[:40]}... -> {result[:30]}...")
        except ValueError as e:
            print(f"❌ {query[:40]}... -> {e}")

    print(f"\nUsage: {llm.get_stats()}")





if __name__ == "__main__":
    demonstrate_model_routing()
    demo_token_budgeting()














           
       



    


