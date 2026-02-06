from llm.groq_llm import get_llm

llm = get_llm()

response = llm.invoke("Hello, how are you? Today its my friends birthday anish raj his gfs are suwathi, Varshini and shruthi, write me a song for him gimme lyrics in tamil but like in tanglish")
print(response.content)