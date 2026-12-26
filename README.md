<img src="assets/map.svg" width="100%" alt="Pixel-art map of Nilay Raut's work. A road runs from Northeastern to Aegis, a castle, then FDA Copilot, an apothecary, and ends at a marsh labelled Hallucination Research, where a traveller with a lantern asks a ghost: Source?">

**I build LLM systems end to end, then test whether they actually work.**

I'm an AI Research Engineer at Humanitarians AI (nonprofit research fellowship), working on one question: when an AI answers from a document, does the document really support what it said?

The map shows my path so far, in order. I finished my MS in Information Systems at Northeastern in May 2026, where I built Aegis as my capstone. FDA Copilot came next as its own project, and the hallucination research is my current fellowship work.

[LinkedIn](https://linkedin.com/in/nilayraut) · [Hugging Face](https://huggingface.co/NilayR) · [Substack](https://substack.com/@nilayraut) · [nilayr.raut@gmail.com](mailto:nilayr.raut@gmail.com)

## Featured projects

<table>
  <tr>
    <td width="120" align="center"><a href="https://github.com/NilayRaut/aegis-llm-gateway"><img src="assets/aegis.svg" width="110" alt="Castle: Aegis LLM Gateway"></a></td>
    <td>
      <h3><a href="https://github.com/NilayRaut/aegis-llm-gateway">Aegis LLM Gateway</a></h3>
      <p>Sends each prompt to the cheapest model that can handle it, with a semantic cache and a safety gate in front. <b>40–60% cheaper than sending everything to GPT-4o</b> on a 50-request synthetic workload. I also tested its hallucination check on held-out data, found it only catches made-up premises, and documented that limit.</p>
      <p><a href="https://aegis-llm-gateway.vercel.app">Live demo</a> (first request may take ~1 min) · FastAPI, LangGraph, React/TypeScript, SQLite</p>
    </td>
  </tr>
  <tr>
    <td width="120" align="center"><a href="https://github.com/NilayRaut/fda-validator"><img src="assets/fda.svg" width="110" alt="Apothecary: FDA Drug Regulatory Copilot"></a></td>
    <td>
      <h3><a href="https://github.com/NilayRaut/fda-validator">FDA Drug Regulatory Copilot</a></h3>
      <p>Two research agents work in parallel on live openFDA and ClinicalTrials.gov data, then an independent critic tries to prove them wrong. <b>Confidence scores are computed from the evidence, never written by the LLM.</b> If no record exists, it says so.</p>
      <p><a href="https://fda-validator-fv6rokqkrtsnfv962ynssa.streamlit.app/">Live demo</a> (may need ~30 s to wake) · LangGraph, W&amp;B Weave, Streamlit</p>
    </td>
  </tr>
  <tr>
    <td width="120" align="center"><a href="https://github.com/NilayRaut/humanitarians-fellowship"><img src="assets/research.svg" width="110" alt="Haunted marsh: hallucination research"></a></td>
    <td>
      <h3><a href="https://github.com/NilayRaut/humanitarians-fellowship">Hallucination research</a></h3>
      <p>My fellowship work at Humanitarians AI. In the RAGTruth benchmark, <b>74% of "Subtle Baseless Info" spans (1,861 of 2,527)</b> are labeled true but unsupported by the source. So an answer can be right and still count as a hallucination. I'm studying what that means for the tools that check RAG answers.</p>
      <p>Python, RAGTruth</p>
    </td>
  </tr>
</table>

## More projects

| Project | Result | Stack |
|---|---|---|
| [Parallel Video Recognition](https://github.com/yashdeep94/parallel_video_recognition) | 70% less end-to-end time on a 220K-video dataset; 15.5× faster preprocessing | SLURM, Dask, PyTorch DDP/FSDP |
| [DPO Preference Optimization](https://huggingface.co/NilayR) | +8.8% vocabulary diversity; 4 models and 2 datasets published | TRL, Llama-3.2-1B, PairRM |
| [Instruction Backtranslation](https://github.com/NilayRaut/Self-Alignment-with-Instruction-Backtranslation) | 95% less manual labeling, training 0.0622% of parameters with LoRA | LLaMA-2-7B, PEFT |
| [RentSentry](https://github.com/NilayRaut/rentsentry) | Rental scam detector with a 0–100 trust score; hackathon build, team of 4 | FastAPI, OpenAI, Claude |
| [RAG Financial Assistant](https://github.com/NilayRaut/financial_content_assistant) | 90% answer accuracy; +40% retrieval relevance from better chunking | LangChain, FAISS |
| [FinBERT Sentiment](https://github.com/NilayRaut/finbert-sentiment-optimization) | 97.4% accuracy on Financial PhraseBank | Hugging Face, Gradio |

## Tech stack

- **LLMs and agents:** LangGraph, LangChain, RAG, FAISS, LLM evaluation, W&B Weave
- **Training:** PyTorch, Hugging Face (Transformers, TRL, PEFT), LoRA, DPO, DDP/FSDP, SLURM, Dask
- **Backend:** Python, FastAPI, REST APIs, SQL, SQLite, pytest, Linux
- **Frontend:** TypeScript, React, Next.js

## Achievements

- **Microsoft Certified:** Azure AI Apps and Agents Developer Associate (AI-103), September 2026
- **Hugging Face:** [6 models and 3 datasets](https://huggingface.co/NilayR) on preference optimization and instruction tuning
- **Publication:** co-author, [E-Commerce Product Price Tracker using Dynamic Pricing Algorithm](https://doi.org/10.22214/ijraset.2023.51478) (IJRASET, 2023)
- **Honors:** Academic Excellence Medal, twice, during my BE in Computer Engineering

Working on something similar? [Email me](mailto:nilayr.raut@gmail.com).
