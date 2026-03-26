"""
Search service for querying academic paper databases
"""
import httpx
from typing import List, Dict, Optional
import asyncio


class SearchService:
    """Service for searching academic papers"""

    def __init__(self):
        self.arxiv_api = "http://export.arxiv.org/api/query"
        self.semantic_scholar_api = "https://api.semanticscholar.org/graph/v1"
        self.semantic_scholar_key = None  # Optional API key

    async def search_arxiv(
        self,
        query: str,
        max_results: int = 10,
        start: int = 0,
        sort_by: str = "relevance"
    ) -> List[Dict]:
        """Search arXiv for papers"""
        # Map sort_by to arXiv's sort options
        arxiv_sort = {
            "relevance": "relevance",
            "date": "lastUpdatedDate",
            "citations": "relevance"
        }.get(sort_by, "relevance")

        params = {
            "search_query": f"all:{query}",
            "start": start,
            "max_results": max_results,
            "sortBy": arxiv_sort,
            "sortOrder": "descending"
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(self.arxiv_api, params=params)
            return self._parse_arxiv_response(response.text)

    def _parse_arxiv_response(self, xml_content: str) -> List[Dict]:
        """Parse arXiv ATOM XML response"""
        import xml.etree.ElementTree as ET

        papers = []
        try:
            root = ET.fromstring(xml_content)
            for entry in root.findall(".//{http://www.w3.org/2005/Atom}entry"):
                title = entry.find(".//{http://www.w3.org/2005/Atom}title").text
                summary = entry.find(".//{http://www.w3.org/2005/Atom}summary").text
                authors = [a.find("{http://www.w3.org/2005/Atom}name").text
                          for a in entry.findall(".//{http://www.w3.org/2005/Atom}author")]

                # Get published date
                published = entry.find(".//{http://www.w3.org/2005/Atom}published")
                date = published.text[:10] if published is not None else None

                # Get arXiv ID and URL
                id_elem = entry.find(".//{http://www.w3.org/2005/Atom}id")
                arxiv_id = id_elem.text.split("/")[-1] if id_elem is not None else ""

                # Get PDF URL
                links = entry.findall(".//{http://www.w3.org/2005/Atom}link")
                pdf_url = ""
                for link in links:
                    if link.get("title") == "pdf":
                        pdf_url = link.get("href", "")
                        break

                papers.append({
                    "paper_id": f"arxiv:{arxiv_id}",
                    "title": title.strip().replace("\n", " "),
                    "authors": authors,
                    "date": date,
                    "abstract": summary.strip(),
                    "url": pdf_url or f"https://arxiv.org/abs/{arxiv_id}",
                    "source": "arXiv"
                })
        except Exception as e:
            print(f"Error parsing arXiv response: {e}")

        return papers

    async def search_semantic_scholar(
        self,
        query: str,
        max_results: int = 10,
        fields: str = "title,authors,year,abstract,url,citationCount"
    ) -> List[Dict]:
        """Search Semantic Scholar for papers"""
        headers = {}
        if self.semantic_scholar_key:
            headers["x-api-key"] = self.semantic_scholar_key

        params = {
            "query": query,
            "limit": max_results,
            "fields": fields
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(
                f"{self.semantic_scholar_api}/paper/search",
                headers=headers,
                params=params
            )

            if response.status_code == 200:
                data = response.json()
                return self._parse_semantic_scholar_response(data)
            return []

    def _parse_semantic_scholar_response(self, data: Dict) -> List[Dict]:
        """Parse Semantic Scholar API response"""
        papers = []

        for paper in data.get("data", []):
            authors = [a.get("name", "Unknown") for a in paper.get("authors", [])]

            papers.append({
                "paper_id": f"semantic:{paper.get('paperId', '')}",
                "title": paper.get("title", ""),
                "authors": authors,
                "date": str(paper.get("year", "")),
                "abstract": paper.get("abstract", ""),
                "url": paper.get("url", ""),
                "citations": paper.get("citationCount", 0),
                "source": "Semantic Scholar"
            })

        return papers

    async def search(
        self,
        query: str,
        max_results: int = 10,
        sort_by: str = "relevance",
        domains: Optional[List[str]] = None
    ) -> List[Dict]:
        """Search across multiple sources"""
        # Determine which sources to use based on domains
        use_arxiv = not domains or "cs" in domains or "physics" in domains
        use_semantic = True

        tasks = []
        results_per_source = max_results // 2 if use_arxiv and use_semantic else max_results

        if use_arxiv:
            tasks.append(self.search_arxiv(query, results_per_source, sort_by=sort_by))

        if use_semantic:
            tasks.append(self.search_semantic_scholar(query, results_per_source))

        all_results = []
        if tasks:
            source_results = await asyncio.gather(*tasks, return_exceptions=True)
            for result in source_results:
                if isinstance(result, list):
                    all_results.extend(result)

        # Deduplicate by title (case-insensitive)
        seen_titles = set()
        unique_results = []
        for paper in all_results:
            title_lower = paper.get("title", "").lower()
            if title_lower not in seen_titles:
                seen_titles.add(title_lower)
                unique_results.append(paper)

        # Sort results
        if sort_by == "date":
            unique_results.sort(key=lambda x: x.get("date", ""), reverse=True)
        elif sort_by == "citations":
            unique_results.sort(key=lambda x: x.get("citations", 0), reverse=True)
        # relevance keeps the default order from APIs

        return unique_results[:max_results]


# Singleton instance
search_service = SearchService()