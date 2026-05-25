# Environment Variables Reference

| Variable | Used By | Required | Description |
|----------|---------|----------|-------------|
| `HF_TOKEN` | magic-data-loading | For private datasets | HuggingFace Hub auth token |
| `HUGGING_FACE_HUB_TOKEN` | magic-data-loading | Alternative | Alias for HF_TOKEN |
| `DATABASE_URL` | magic-data-loading | For DB tasks | SQLAlchemy connection string |
| `MAGIC_LLM_MODEL` | magic-data-synthesis | For synthesis | LLM model name |
| `MAGIC_LLM_BASE_URL` | magic-data-synthesis | For synthesis | LLM API base URL |
| `MAGIC_LLM_API_KEY` | magic-data-synthesis | For synthesis | LLM API key |
| `MAGIC_LLM_MAX_TOKENS` | magic-data-synthesis | Optional | Max tokens per generation |
| `MPLBACKEND` | magic-data-visualization | Recommended | Set to `Agg` for headless envs |
| `GOOGLE_API_KEY` | magic-workspace-init | Optional | Google API access |

## .env template

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```
