# steamworks-qaa
Question and Answering LLM-based System for the [Steamworks](https://partner.steamgames.com/doc/home) toolset.

- LLM
    - llama3:8b
- RAG Framework
    - LlamaIndex
- Vector Database
    - Chroma
- Embedding Model
    - nomic-embed-text

# Requirements
- Ollama
- Python 3.14+
- requirements.txt (everything inside)
# Guide (Windows, may be different for other OS's)
**Make sure you are inside the src directory!**
1. Install Ollama and Python 3.14+
2. Install the Models:

    2.1. ollama pull llama3:8b

    2.2. ollama pull nomic-embed-text

3. Set-up a virtual environment (venv):
- If you already have set-up a venv, you can skip this step.
```powershell
python -m venv .venv
```
4. Activate the virtual environment
```powershell
.venv\Scripts\activate
```
5. Install all required libraries
- If you already have set-up a venv, you can skip this step.
```powershell
pip install -r requirements.txt
```
6. Set-up Crawl4AI
- If you already have set-up crawl4ai, you can skip this step.
```powershell
crawl4ai-setup
```
7. If you want to redownload the steamworks data, run `crawler.py`, inside the `crawler/` folder.
- You can skip this step entirely if you wish to use the "default" data.
```powershell
cd .\crawler
python .\crawler.py
```
Once the crawler finishes (should take a while), go back to `src/`:
```powershell
cd ..
```
8. Initialize the embeddings database.
- You only need to do this step once. If you do not have a decent GPU, this step will take a while (grab some popcorn).
```powershell
python .\initialize_emb_db.py
```
9. You can now use the LLM!
```powershell
python .\main.py
```
Once you see a ">", you can begin writting.

10. To leave, write "exit" instead of a prompt.
```powershell
> exit
```