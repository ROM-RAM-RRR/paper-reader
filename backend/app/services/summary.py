"""
Summary generation service using AI
Supports both Anthropic Claude and OpenAI API formats
"""
import os
import json
from typing import List, Dict, Optional


class SummaryService:
    """Service for generating paper summaries and identifying innovations"""

    def __init__(self):
        self.enabled = False
        self.provider = None
        self.client = None

        # Check for Anthropic API key
        anthropic_key = os.getenv("ANTHROPIC_API_KEY")
        # Check for OpenAI API key (supports sk- prefix)
        openai_key = os.getenv("OPENAI_API_KEY")

        if anthropic_key:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=anthropic_key)
                self.enabled = True
                self.provider = "anthropic"
                print("Using Anthropic Claude API for summaries")
            except ImportError:
                print("Warning: anthropic package not installed")

        elif openai_key:
            try:
                import openai
                self.client = openai.OpenAI(api_key=openai_key)
                self.enabled = True
                self.provider = "openai"
                print("Using OpenAI API for summaries")
            except ImportError:
                print("Warning: openai package not installed")

        if not self.enabled:
            print("Warning: No AI API key set. AI summary disabled.")
            print("Set ANTHROPIC_API_KEY or OPENAI_API_KEY to enable AI summaries.")

    async def generate_summary(
        self,
        title: str,
        abstract: str,
        authors: Optional[List[str]] = None
    ) -> Dict[str, any]:
        """Generate a summary and identify innovations for a paper"""

        if not self.enabled or not abstract:
            # Return basic info if AI is disabled
            return {
                "summary": abstract[:500] + "..." if len(abstract) > 500 else abstract,
                "innovations": [],
                "success": False,
                "reason": "AI disabled or no abstract available" if not abstract else "No API key"
            }

        # Build the prompt for the AI
        prompt = self._build_prompt(title, abstract, authors)

        try:
            if self.provider == "anthropic":
                response = self.client.messages.create(
                    model="claude-3-haiku-20240307",
                    max_tokens=800,
                    messages=[{"role": "user", "content": prompt}]
                )
                response_text = response.content[0].text
            elif self.provider == "openai":
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    max_tokens=800,
                    messages=[{"role": "user", "content": prompt}]
                )
                response_text = response.choices[0].message.content

            return self._parse_ai_response(response_text)

        except Exception as e:
            print(f"Error generating summary: {e}")
            return {
                "summary": abstract[:500] + "..." if len(abstract) > 500 else abstract,
                "innovations": [],
                "success": False,
                "reason": str(e)
            }

    def _build_prompt(
        self,
        title: str,
        abstract: str,
        authors: Optional[List[str]] = None
    ) -> str:
        """Build the prompt for AI analysis"""

        author_str = ", ".join(authors) if authors else "Unknown"

        prompt = f"""Analyze the following academic paper and provide:

1. A SUMMARY (200-300 words): Explain the main purpose, methodology, and findings of the paper.

2. INNOVATIONS (2-4 key points): Identify the novel contributions or breakthroughs this paper makes to the field.

Paper Information:
- Title: {title}
- Authors: {author_str}
- Abstract: {abstract}

Please format your response as:
---
SUMMARY:
[Your summary here]

INNOVATIONS:
- [Innovation 1]
- [Innovation 2]
- [Innovation 3]
---
"""
        return prompt

    def _parse_ai_response(self, response: str) -> Dict[str, any]:
        """Parse the AI response into structured format"""

        parts = response.split("---")
        summary = ""
        innovations = []

        for part in parts:
            if "SUMMARY:" in part:
                summary = part.split("SUMMARY:")[1].split("INNOVATIONS:")[0].strip()
            elif "INNOVATIONS:" in part:
                innov_part = part.split("INNOVATIONS:")[1].strip()
                # Parse bullet points
                for line in innov_part.split("\n"):
                    line = line.strip().lstrip("- ").lstrip("* ")
                    if line:
                        innovations.append(line)

        return {
            "summary": summary,
            "innovations": innovations[:4],  # Limit to 4 innovations
            "success": True,
            "reason": None
        }

    async def batch_generate(
        self,
        papers: List[Dict],
        max_concurrent: int = 3
    ) -> List[Dict]:
        """Generate summaries for multiple papers concurrently"""

        import asyncio

        async def process_paper(paper: Dict) -> Dict:
            result = await self.generate_summary(
                paper.get("title", ""),
                paper.get("abstract", ""),
                paper.get("authors", [])
            )

            paper["summary"] = result.get("summary", paper.get("abstract", ""))
            paper["innovations"] = result.get("innovations", [])
            paper["ai_generated"] = result.get("success", False)

            return paper

        # Process papers with limited concurrency
        semaphore = asyncio.Semaphore(max_concurrent)

        async def limited_process(paper: Dict):
            async with semaphore:
                return await process_paper(paper)

        tasks = [limited_process(p) for p in papers]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Handle any exceptions
        processed = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                processed.append(papers[i])
            else:
                processed.append(result)

        return processed


# Singleton instance
summary_service = SummaryService()