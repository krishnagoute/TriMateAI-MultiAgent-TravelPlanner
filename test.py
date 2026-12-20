from tools.tavily_tool import tavily_search

if __name__ == "__main__":
    query = "best travel destinations in France"
    results = tavily_search(query)
    print(results)