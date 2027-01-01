# Image Caption Search

A natural-language image search tool powered by Claude AI and Voyage AI embeddings. Describe what you're looking for in plain English and the tool finds the most semantically similar images in your local collection.

## How It Works

1. **You describe what you want** — e.g. `"a dog playing in the snow"`
2. **Claude (Haiku) reasons** about which tool to call next in an agentic loop
3. **You select a directory** of images to search
4. **Claude (Sonnet) captions each image** with a semantic description optimized for search
5. **Voyage AI embeds** both the image captions and your query as vectors
6. **Cosine similarity** ranks the images and returns the top 3 matches
7. **Claude (Haiku) synthesizes** the results into a readable summary

## Prerequisites

- Python 3.11+
- An [Anthropic API key](https://console.anthropic.com/)
- A [Voyage AI API key](https://dash.voyageai.com/)

## Setup

**1. Clone the repository**

```bash
git clone <your-repo-url>
cd image-caption-search-vector-project
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your-anthropic-api-key
VOYAGE_API_KEY=your-voyage-api-key
```

## Usage

```bash
python main.py
```

You will be prompted to describe what you're looking for:

```
Image Caption Search
--------------------
Describe what you're looking for and I'll find the most semantically similar images in your collection.
Example: "a dog playing in the snow" or "sunset over the ocean"
(type 'exit' to quit)

Search: a robot and an animal
```

The tool will then ask you to select a directory containing your images, process and embed each one, and return the top 3 most semantically similar results.

**Supported image formats:** `.png`, `.jpg`, `.jpeg`, `.gif`, `.bmp`, `.webp`

## Project Structure

| File | Purpose |
|------|---------|
| `main.py` | Entry point and main agentic loop |
| `ClaudeReason.py` | Claude Haiku tool-selection reasoning step |
| `ClaudeImageSummarize.py` | Claude Sonnet image captioning |
| `ClaudeSynthesize.py` | Claude Haiku result summarization |
| `EmbedText.py` | Voyage AI text embedding (`voyage-3`) |
| `EmbedDirectory.py` | Processes and embeds all images in a directory |
| `LocateImageIndex.py` | Cosine similarity search over image embeddings |
| `ToolExecutor.py` | Dispatches tool calls from the reasoning step |
| `Chat.py` | Manages conversation/turn history |

## Models Used

| Task | Model |
|------|-------|
| Tool selection & synthesis | `claude-haiku-4-5` |
| Image captioning | `claude-sonnet-5-6` |
| Text & image embeddings | `voyage-3` (Voyage AI) |
