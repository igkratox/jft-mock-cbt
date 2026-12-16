# OmniRoute + Free AI Token Stack (Banglish Guide)

Ei setup korle tomar **Antigravity weekly limit 0% khoroch** kore **2,400+ Bangla explanation script, Kanji story, Vocab story** Python diye batch e generate korte parba!

---

## Step 1: OmniRoute Install & Run (Termux e)
Node.js (`v26.13.1`) already installed ache. Direct run koro:
```bash
npm install -g omniroute
omniroute
```
Dashboard open hobe: `http://localhost:20128`  
Local OpenAI-compatible API endpoint: `http://localhost:20128/v1`

---

## Step 2: Best Free API Keys (OmniRoute e Add Korar Jonno)
Sobgula 100% free tier dey (no credit card needed):

1. **Google AI Studio (Best for Bangla + Japanese):**
   - Link: `https://aistudio.google.com/apikey`
   - Free tier: Gemini 2.5 Flash / 2.5 Flash-Lite — Bangla & Japanese lekha sobcheye accurate!
2. **Groq (Super Fast):**
   - Link: `https://console.groq.com/keys`
   - Free tier: Llama 3.3 70B, Qwen, Gemma — daily free requests.
3. **Cerebras (Ultra Fast):**
   - Link: `https://cloud.cerebras.ai/`
   - Free tier: 1M tokens/day free!
4. **OpenRouter (`:free` models):**
   - Link: `https://openrouter.ai/keys`
   - Free models: DeepSeek, Qwen, Llama (`:free` tag deoya sob model free).
5. **GitHub Models (Free with GitHub account):**
   - Link: `https://github.com/settings/tokens` (PAT token)
   - Free access to GPT-4o-mini, Llama, DeepSeek via GitHub Models!
6. **Mistral AI (`Experiment` free tier):**
   - Link: `https://console.mistral.ai/`
7. **NVIDIA NIM (Free API credits):**
   - Link: `https://build.nvidia.com/`

**Pro Tip:** OmniRoute Dashboard e giye ei keys gula add kore ekta **Fallback Combo** banaba:
`Google AI Studio (Primary) → GitHub Models → Groq → Cerebras → OpenRouter :free`  
Ekta limit khele OmniRoute auto porer tay switch korbe!

---

## Step 3: Batch Script Run Koro (0% Antigravity Token!)
OmniRoute chalaiye arek ta Termux tab e:
```bash
cd ~/jft-mock-cbt
python3 batch_explain_gen.py --mock m01
```
Eta `data/exp/m01.json` e auto-save korbe (resume support shoho — majhe bondho hoileo abar chalaile shesh jayga theke shuru hobe).

---

## Backup Alternatives (OmniRoute Charao Aro 2 ta)
1. **CLIProxyAPI (`router-for-me/CLIProxyAPI`):** Free Google/Qwen OAuth account ke local OpenAI endpoint banay.
2. **LiteLLM (`pip install 'litellm[proxy]'`):** Production-grade fallback router jodi Python e custom config chao.
