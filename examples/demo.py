"""Demo for mimo-paper-researcher."""
import asyncio
from src.core.engine import PaperResearcherEngine


async def main():
    engine = PaperResearcherEngine(api_key="demo_key")
    print("🔬 Research Paper Assistant Demo\n")

    # Literature Review
    print("📚 Generating Literature Review...")
    result = await engine.process("Transformer architectures in NLP", "literature_review")
    print(f"Result: {result}\n")

    # Citation
    print("📝 Formatting Citation...")
    cite = await engine.format_citation("Vaswani et al. 2017 Attention Is All You Need NeurIPS", "APA")
    print(f"Citation: {cite}")


if __name__ == "__main__":
    asyncio.run(main())
