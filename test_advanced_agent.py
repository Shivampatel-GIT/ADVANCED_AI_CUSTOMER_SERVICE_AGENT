from agent.advanced_graph import run_agent

result = run_agent(
    message="Where is my order?",
    customer_id="C101",
    order_id="ORD1001"
)

print(result["response"])