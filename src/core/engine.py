"""PaperResearcherEngine — AI research paper assistant."""
import os
import json
import aiohttp


class PaperResearcherEngine:
    """AI-powered research paper assistant using MiMo V2.5."""

    SYSTEM_PROMPT = """You are an expert research paper assistant. You help researchers by:
1. Generating comprehensive literature reviews
2. Identifying research gaps in a field
3. Suggesting research methodologies
4. Formatting citations in various styles
5. Exploring related topics

Always respond in structured JSON with relevant fields for the requested task.
Be thorough, academic in tone, and cite specific research areas."""

    def __init__(self, api_key=None, api_url=None, model=None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "demo_key")
        self.api_url = api_url or os.getenv("MIMO_API_URL", "https://api.xiaomi.com/v1/chat/completions")
        self.model = model or os.getenv("MIMO_MODEL", "MiMo-V2.5")

    async def _call_api(self, system_prompt: str, user_msg: str) -> dict:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_msg}
            ],
            "temperature": 0.7,
            "max_tokens": 2500
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.api_url, json=payload,
                    headers={"Authorization": f"Bearer {self.api_key}",
                             "Content-Type": "application/json"},
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as resp:
                    data = await resp.json()
                    content = data["choices"][0]["message"]["content"]
                    try:
                        return json.loads(content)
                    except json.JSONDecodeError:
                        return {"raw_response": content}
        except Exception as e:
            return {"error": str(e)}

    async def process(self, topic: str, task: str = "literature_review") -> dict:
        """Process a research task on a given topic."""
        tasks = {
            "literature_review": f"Generate a comprehensive literature review on: {topic}. Include key themes, major findings, and research trends.",
            "gap_analysis": f"Identify research gaps in the field of: {topic}. Suggest potential research questions and opportunities.",
            "methodology": f"Suggest research methodologies for studying: {topic}. Include qualitative and quantitative approaches.",
            "summary": f"Generate an executive summary of the current state of research in: {topic}.",
            "explorer": f"Explore related topics and sub-fields connected to: {topic}. Map the research landscape."
        }
        user_msg = tasks.get(task, tasks["literature_review"])
        result = await self._call_api(self.SYSTEM_PROMPT, user_msg)
        result["topic"] = topic
        result["task"] = task
        return result

    async def format_citation(self, paper_info: str, style: str = "APA") -> dict:
        """Format a citation in the specified style."""
        prompt = f"Format this paper information as a {style} citation: {paper_info}"
        return await self._call_api(
            f"You are a citation formatting expert. Format citations in {style} style precisely.", prompt)

    async def compare_papers(self, paper1: str, paper2: str) -> dict:
        """Compare two research papers."""
        prompt = f"Compare and contrast these two research papers:\nPaper 1: {paper1}\nPaper 2: {paper2}"
        return await self._call_api(
            "You are a research analysis expert. Compare papers on methodology, findings, and contributions.", prompt)
