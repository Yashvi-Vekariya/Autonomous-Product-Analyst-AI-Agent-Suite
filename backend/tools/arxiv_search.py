import arxiv

class ArxivTool:
    def search(self, query: str, max_results: int = 3) -> dict:
        try:
            client = arxiv.Client()
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance
            )
            
            results = list(client.results(search))
            
            sources = []
            content = []
            
            for result in results:
                sources.append(result.entry_id)
                content.append(f"""
                Title: {result.title}
                Authors: {', '.join([author.name for author in result.authors])}
                Abstract: {result.summary}
                Published: {result.published}
                """)
            
            return {
                "sources": sources,
                "content": content
            }
        except Exception as e:
            print(f"Arxiv search error: {e}")
            return {"sources": [], "content": []}