# Nilay Raut | LLM & AI Engineer
**AI Research Engineer @ Humanitarians AI** (nonprofit research fellowship): source-grounded hallucination verification for LLM/RAG systems  
**Northeastern University** | MS in Information Systems (May 2026)  
**Focus:** Multi-agent LLM pipelines, RAG evaluation, fine-tuning & alignment (DPO, LoRA), distributed training  

---

### 🔬 Research & Engineering Highlights

| Project | Key Result | Stack |
|---------|-----------|-------|
| [Hallucination verification research](https://github.com/NilayRaut/humanitarians-fellowship) | Found that 74% of RAGTruth's "Subtle Baseless Info" spans (1,861 of 2,527) are labeled true but unsupported by the source; designed a follow-up pilot on the WiCE claim-verification dataset | Python, RAGTruth, WiCE |
| [FDA Drug Regulatory Copilot](https://github.com/NilayRaut/fda-validator) | Parallel research agents + independent adversarial critic over live openFDA / ClinicalTrials.gov data; deterministic confidence scores, refuses to fabricate when no record exists ([live demo](https://fda-validator-fv6rokqkrtsnfv962ynssa.streamlit.app/), may take ~30 s to wake) | LangGraph, W&B Weave, Streamlit |
| [Aegis LLM Gateway](https://github.com/NilayRaut/aegis-llm-gateway) | Cost-aware routing across 5 model tiers + semantic cache: 40–60% cheaper than GPT-4o-only; held-out TriviaQA study scoped its hallucination check to fabricated-premise prompts ([live demo](https://aegis-llm-gateway.vercel.app)) | FastAPI, LangGraph, React/TypeScript, SQLite |
| [RentSentry](https://github.com/NilayRaut/rentsentry) | Rental scam detector with weighted trust scoring (LLM 60% + price signal 40%); real-time red-flag extraction; built at SharkHack (24h, team of 4) | FastAPI, Claude Haiku, OpenAI, httpx, BeautifulSoup |
| [Instruction Backtranslation](https://github.com/NilayRaut/Self-Alignment-with-Instruction-Backtranslation) | 95% manual labeling reduction; 0.0622% trainable params via LoRA on A100 | LLaMA-2-7B, PEFT, bitsandbytes |
| [DPO Preference Optimization](https://huggingface.co/NilayR) | +8.8% vocabulary diversity; iterative self-rewarding loop over 2 iterations; 4 models + 2 datasets on Hugging Face | TRL, LLaMA-3.2-1B, GPT-4 API, PairRM |
| [Parallel Video Recognition](https://github.com/yashdeep94/parallel_video_recognition) | 70% E2E speedup; 15.5× CPU preprocessing via Dask on 220K-video dataset | SLURM, DDP, FSDP2, I3D |
| [RAG Financial Assistant](https://github.com/NilayRaut/financial_content_assistant) | 90% answer accuracy; +40% retrieval relevance via optimized chunking | LangChain, FAISS, GPT-3.5, ada-002 |
| [FinBERT Sentiment](https://github.com/NilayRaut/finbert-sentiment-optimization) | 97.4% accuracy, 7.5× over baseline | DistilBERT, HuggingFace, Gradio |

### 🛠 Technical Stack
* **AI/ML:** PyTorch, Hugging Face (Transformers, TRL, PEFT), LoRA, DPO, LangGraph, LangChain, FAISS.
* **Data & Performance:** Dask, Joblib, NumPy, Pandas, Scikit-learn, SLURM, PyTorch DDP/FSDP.
* **Backend & Infra:** Python (FastAPI), Redis, Docker, SQLite, REST APIs, pytest, W&B Weave, Fedora Linux.
* **Frontend:** React, TypeScript, Next.js, Node.js.

### 📂 Research & Artifacts
* **Certification:** Microsoft Certified: Azure AI Apps and Agents Developer Associate (AI-103), Sep 2026.
* **Hugging Face:** Published **6 models and 3 datasets** on preference optimization and instruction tuning.
* **Publications:** Co-author of "E-Commerce Product Price Tracker using Dynamic Pricing Algorithm" (IJRASET, 2023).
* **Honors:** 2× recipient of the **Academic Excellence Medal** for top academic distinction.

### 📬 Connect with Me
- **Professional:** [LinkedIn](https://linkedin.com/in/nilayraut) | [Hugging Face](https://huggingface.co/NilayR) | [Substack](https://substack.com/@nilayraut)
- **Email:** [nilayr.raut@gmail.com](mailto:nilayr.raut@gmail.com)
