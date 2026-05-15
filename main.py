from langchain_tavily import TavilySearch
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

queries = [
    "Coffee health benefits and risks",
    "Organic coffee benefits",
    "Coffee and mental health",
]


def search_for_articles(queries):
    tavily_search = TavilySearch(
        max_results=5,
        topic="news",
        search_depth="basic",
        time_range="week",
        include_raw_content=False,
        include_answer=False,
    )

    all_results = []

    for query in queries:
        try:
            results = tavily_search.invoke({"query": query})
            all_results.append({
                "query": query,
                "results": results
            })
        except Exception as error:
            print(f"Search failed for query '{query}': {error}")

    return all_results


def generate_newsletter(search_results):
    prompt = f"""
You are a professional newsletter writer.

Create a concise and engaging newsletter based on the search results below.

SEARCH RESULTS:
{search_results}

Requirements:
- Write in markdown format.
- Use clear headings and bullet points where useful.
- Keep the newsletter under 500 words.
- For EACH story, include the source URL and date from the search results.
- Do not invent sources, dates, claims, or statistics.
"""

    model = init_chat_model("gemini-3-flash-preview", model_provider="google-genai")
    response = model.invoke(prompt)

    if isinstance(response.content, list):
        return response.content[0]["text"]

    return response.content


output = search_for_articles(queries)
newsletter = generate_newsletter(output)

print(newsletter)

with open("article.md", "w", encoding="utf-8") as file:
    file.write(newsletter)