<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Pixel-art banner: Nilay Raut, AI Research Engineer. On a Boston rooftop at night, a developer shines a flashlight on a ghost and asks: Source?">
</p>

I build LLM systems end to end, then test whether they actually work.

Right now I'm an **AI Research Engineer at Humanitarians AI** (nonprofit research fellowship), working on hallucination checks for RAG systems: does the source really support what the model just said? I finished my MS in Information Systems at Northeastern in May 2026.

**Open to ML, GenAI, Applied AI and backend engineering roles.** Boston, remote, or happy to relocate within the US.

<p>
  <a href="mailto:nilayr.raut@gmail.com"><img src="assets/btn-email.svg" height="34" alt="Email"></a>
  <a href="https://linkedin.com/in/nilayraut"><img src="assets/btn-linkedin.svg" height="34" alt="LinkedIn"></a>
  <a href="https://huggingface.co/NilayR"><img src="assets/btn-huggingface.svg" height="34" alt="Hugging Face"></a>
  <a href="https://substack.com/@nilayraut"><img src="assets/btn-substack.svg" height="34" alt="Substack"></a>
</p>

## <img src="assets/icon-trophy.svg" height="28" align="absmiddle" alt=""> Main quests: featured projects

<table>
  <tr>
    <td width="90" align="center"><img src="assets/ghost.svg" width="80" alt="Pixel ghost"></td>
    <td>
      <h3>Hallucination verification research</h3>
      <p>In the RAGTruth benchmark, <b>74% of "Subtle Baseless Info" spans (1,861 of 2,527)</b> are labeled true but unsupported by the source. So an answer can be right and still count as a hallucination. I'm studying what that means for the tools that check RAG answers.</p>
      <p><sub>Python · RAGTruth</sub></p>
      <p><a href="https://github.com/NilayRaut/humanitarians-fellowship">Code and notes</a></p>
    </td>
  </tr>
  <tr>
    <td width="90" align="center"><img src="assets/pill.svg" width="80" alt="Pixel pill"></td>
    <td>
      <h3>FDA Drug Regulatory Copilot</h3>
      <p>Two research agents work in parallel on live openFDA and ClinicalTrials.gov data, then an independent critic tries to prove them wrong. <b>Confidence scores are computed from the evidence, never written by the LLM.</b> If no record exists, it says so.</p>
      <p><sub>LangGraph · W&amp;B Weave · Streamlit</sub></p>
      <p><a href="https://fda-validator-fv6rokqkrtsnfv962ynssa.streamlit.app/">Live demo</a> (may need ~30 s to wake) · <a href="https://github.com/NilayRaut/fda-validator">Code</a></p>
    </td>
  </tr>
  <tr>
    <td width="90" align="center"><img src="assets/shield.svg" width="80" alt="Pixel shield with one path splitting into three"></td>
    <td>
      <h3>Aegis LLM Gateway</h3>
      <p>Sends each prompt to the cheapest model that can handle it, with a semantic cache and a safety gate in front. <b>40–60% cheaper than sending everything to GPT-4o</b> on a 50-request synthetic workload. I also tested its hallucination check on held-out data, found it only catches made-up premises, and documented that limit.</p>
      <p><sub>FastAPI · LangGraph · React/TypeScript · SQLite</sub></p>
      <p><a href="https://aegis-llm-gateway.vercel.app">Live demo</a> (first request may take ~1 min) · <a href="https://github.com/NilayRaut/aegis-llm-gateway">Code</a></p>
    </td>
  </tr>
</table>

## <img src="assets/icon-scroll.svg" height="28" align="absmiddle" alt=""> Side quests: more projects

| Project | Result | Stack |
|---|---|---|
| [Parallel Video Recognition](https://github.com/yashdeep94/parallel_video_recognition) | 70% less end-to-end time on a 220K-video dataset; 15.5× faster preprocessing | SLURM, Dask, PyTorch DDP/FSDP |
| [DPO Preference Optimization](https://huggingface.co/NilayR) | +8.8% vocabulary diversity; 4 models and 2 datasets published | TRL, Llama-3.2-1B, PairRM |
| [Instruction Backtranslation](https://github.com/NilayRaut/Self-Alignment-with-Instruction-Backtranslation) | 95% less manual labeling, training 0.0622% of parameters with LoRA | LLaMA-2-7B, PEFT |
| [RentSentry](https://github.com/NilayRaut/rentsentry) | Rental scam detector with a 0–100 trust score; hackathon build, team of 4 | FastAPI, OpenAI, Claude |
| [RAG Financial Assistant](https://github.com/NilayRaut/financial_content_assistant) | 90% answer accuracy; +40% retrieval relevance from better chunking | LangChain, FAISS |
| [FinBERT Sentiment](https://github.com/NilayRaut/finbert-sentiment-optimization) | 97.4% accuracy on Financial PhraseBank | Hugging Face, Gradio |

## <img src="assets/icon-chest.svg" height="28" align="absmiddle" alt=""> Inventory: tech stack

- **LLMs and agents:** LangGraph, LangChain, RAG, FAISS, LLM evaluation, W&B Weave
- **Training:** PyTorch, Hugging Face (Transformers, TRL, PEFT), LoRA, DPO, DDP/FSDP, SLURM, Dask
- **Backend:** Python, FastAPI, REST APIs, SQL, SQLite, pytest, Linux
- **Frontend:** TypeScript, React, Next.js

## <img src="assets/icon-floppy.svg" height="28" align="absmiddle" alt=""> Achievements

- **Microsoft Certified:** Azure AI Apps and Agents Developer Associate (AI-103), September 2026
- **Hugging Face:** [6 models and 3 datasets](https://huggingface.co/NilayR) on preference optimization and instruction tuning
- **Publication:** co-author, [E-Commerce Product Price Tracker using Dynamic Pricing Algorithm](https://doi.org/10.22214/ijraset.2023.51478) (IJRASET, 2023)
- **Honors:** Academic Excellence Medal, twice, during my BE in Computer Engineering
