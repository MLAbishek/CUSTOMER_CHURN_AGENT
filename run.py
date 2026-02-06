from langchain_layer.orchestration.main_chain import final_chain

query = "Make a analysis for churn risk customer 7795-CFOCW"

result = final_chain.invoke({
    "query": query
})

print(result)
