# Deploying SSE Accelerator

## Fastest: Hugging Face Spaces (recommended)

1. Go to https://huggingface.co/new-space
2. Choose **Gradio** SDK
3. Connect your GitHub account and select the `sse-accelerator` repo
   - Or create a Space and upload the files
4. The Space will build and give you a public URL like `https://huggingface.co/spaces/YOUR_USER/sse-accelerator`

The `README.md` already contains the required YAML frontmatter.

## Alternative: Docker (Render, Railway, Fly.io, Cloud Run)

```bash
docker build -t sse-accelerator .
docker run -p 7860:7860 sse-accelerator
```

Then point your platform at the container.

## Environment variables (optional)

- `LLM_BACKEND=openrouter` or `ollama`
- `OPENROUTER_API_KEY` (if using OpenRouter)
- `OLLAMA_HOST` (if using remote Ollama)

Default works with the built-in mock.
