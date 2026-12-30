# LLM Price Index

**A public, machine-readable record of what LLM inference actually costs — and how that price changes over time.** Refreshed every 6 hours.

<!-- BEGIN STATS -->
**23,702** price points · **1,199** models · **91** platforms · updated **2026-12-30 12:34 UTC** · history since **2026-09-02** (88 snapshots)
<!-- END STATS -->

Every provider publishes today's price. **Nobody publishes yesterday's.** This repo
fixes that by writing the number down every 6 hours, in git, forever.

---

## Same model, very different price

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/dispersion-dark.png">
  <img alt="Input price per provider as a multiple of the cheapest provider, for the most widely-served open models" src="charts/dispersion-light.png">
</picture>

Open-weight models are served by dozens of platforms at wildly different prices for
what is nominally the same set of weights. Across the 44 open models served by 5 or
more platforms, the **median spread is 2.0×** and **48% of models span more than 2×**.

The obvious explanation — cheap endpoints are quantized harder — **does not hold**. Of
those 44 models, the cheapest endpoint runs at full BF16 precision in 20 cases, more
often than FP8 (14) or FP4 (10). The most expensive endpoint is the BF16 one in 31 of
44. What you are mostly paying for is hardware, margin and throughput: the priciest
gpt-oss-120b endpoint is Cerebras at 11.7× the cheapest, and it is selling speed, not
precision. The chart marks quantization by shape and colour so you can check this
yourself.

## What it costs to run each model today

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/cheapest-dark.png">
  <img alt="Input and output price per 1M tokens at the cheapest platform for each popular open model" src="charts/cheapest-light.png">
</picture>

<!-- BEGIN TABLE -->
| Model | Platforms | Cheapest | Input $/M | Output $/M | Spread |
|---|--:|---|--:|--:|--:|
| DeepSeek: DeepSeek V4.1 Flash 1214 | 48 | [PrimaLabs](https://openrouter.ai/provider/primalabs) | $0.03 | $0.15 | 30.0× |
| Z.ai: GLM 5.3 Flash | 37 | [Fireworks](https://fireworks.ai/) | $0.04 | $0.12 | 10.7× |
| DeepSeek: DeepSeek V4.1 Flash 1017 | 35 | [Wafer](https://www.wafer.ai/) | $0.04 | $0.30 | 9.8× |
| MoonshotAI: Kimi K3.1 Pro | 31 | [KT](https://openrouter.ai/provider/kt) | $0.30 | $8.00 | 13.3× |
| Z.ai: GLM 5.3 | 30 | [Wafer](https://www.wafer.ai/) | $0.08 | $1.55 | 21.7× |
| Qwen: Qwen3.8 27B | 23 | [PrimeIntellect](https://openrouter.ai/provider/prime-intellect) | $0.03 | $1.10 | 29.1× |
| Z.ai: GLM 5.4 | 23 | [Thinking Machines](https://thinkingmachines.ai/) | $0.24 | $2.00 | 6.7× |
| Google: Gemma 4 31B | 19 | [PrimeIntellect](https://openrouter.ai/provider/prime-intellect) | $0.06 | $0.10 | 12.3× |
| DeepSeek: DeepSeek V4.1 Flash | 19 | [Wafer](https://www.wafer.ai/) | $0.05 | $0.24 | 6.0× |
| MoonshotAI: Kimi K3 | 17 | [Wafer](https://www.wafer.ai/) | $0.15 | $10.66 | 22.5× |
| Google: Gemma 4 26B A4B  | 16 | [Darkbloom](https://www.darkbloom.dev/) | $0.03 | $0.12 | 4.6× |
| OpenAI: gpt-oss-120b | 16 | [AkashML](https://akashml.com/) | $0.03 | $0.19 | 11.7× |
| Qwen: Qwen4 35B A3B | 15 | [Venice](https://venice.ai/) | $0.02 | $0.15 | 3.0× |
| Z.ai: GLM 5.2 | 14 | [Wafer](https://www.wafer.ai/) | $0.07 | $5.20 | 21.5× |
| DeepSeek: DeepSeek V4 Flash 0731 | 13 | [Wafer](https://www.wafer.ai/) | $0.05 | $0.23 | 4.8× |
<!-- END TABLE -->

## Biggest price moves

<!-- BEGIN MOVES -->
| Date | Model | Platform | Metric | Old | New | Change |
|---|---|---|---|--:|--:|--:|
| 2026-10-11 | DeepSeek: DeepSeek V4.1 Flash | [OpenInference](https://www.openinference.ai/) | input | $0.00 | $0.06 | +49900.0% |
| 2026-10-11 | DeepSeek: DeepSeek V4.1 Flash | [Relace](https://www.relace.ai/) | input | $0.00 | $0.05 | +49900.0% |
| 2026-11-02 | DeepSeek: DeepSeek V4.1 Flash | [OpenInference](https://www.openinference.ai/) | input | $0.00 | $0.04 | +34900.0% |
| 2026-11-02 | DeepSeek: DeepSeek V4.1 Flash | [Relace](https://www.relace.ai/) | input | $0.00 | $0.04 | +34900.0% |
| 2026-10-10 | DeepSeek: DeepSeek V4 Flash 0423 | [OpenInference](https://www.openinference.ai/) | output | $0.01 | $1.54 | +10370.4% |
| 2026-10-10 | DeepSeek: DeepSeek V4 Flash 0731 | [OpenInference](https://www.openinference.ai/) | output | $0.01 | $1.54 | +10370.4% |
| 2026-10-27 | DeepSeek: DeepSeek V4.1 Flash | [OpenInference](https://www.openinference.ai/) | output | $0.01 | $1.00 | +9900.0% |
| 2026-10-27 | DeepSeek: DeepSeek V4.1 Flash 1017 | [OpenInference](https://www.openinference.ai/) | output | $0.01 | $1.00 | +9900.0% |
| 2026-10-07 | DeepSeek: DeepSeek V4 Flash 0423 | [Relace](https://www.relace.ai/) | input | $0.00 | $0.03 | +5900.0% |
| 2026-10-07 | DeepSeek: DeepSeek V4 Flash 0423 | [Relace](https://www.relace.ai/) | cache_read | $0.00 | $0.03 | +5900.0% |
<!-- END MOVES -->

---

## Subscribe

Price changes are published as an **[Atom feed](https://tokencanopy.github.io/price/feed.xml)** —
one entry per move, or a single summary entry when a platform reprices its whole catalogue.

```
https://tokencanopy.github.io/price/feed.xml
```

Drop that into any feed reader, or into a Slack or Discord channel with
`/feed subscribe <url>` to get price-drop alerts where your team already works. The feed
stores nothing about who is reading it — there is no subscriber list.

## Why this exists

OpenRouter already answers "what does this model cost right now, on 105 platforms",
and it does it well — this repo uses it as a primary source rather than competing with
it. What no public API answers is **"what did it cost last month?"**

Price history is the one dataset that cannot be backfilled. It only exists if somebody
starts writing it down. So: every 6 hours, fetch, diff, commit.

## The data

| File | What |
|---|---|
| `data/current/prices.csv` | Today's normalized snapshot, long format, one row per price |
| `data/history/price_changes/YYYY-MM.csv` | **Append-only change log**, one file per UTC month — a row only when a price actually moves. Concatenate the files in name order for the full log |
| `data/current/providers.csv` | Platform → verified homepage, status page, HQ |
| `data/raw/` | Verbatim provider payloads, so any parsing error can be re-run against the original |

Prices move rarely, so the change log stays small while still reconstructing a full
step-function series for any key. To rebuild a series, take the change rows for a key
in `observed_at` order — each row holds the value from that moment until the next.

**Schema** (`prices.csv`): `collected_at, source, platform, model_key, model_name,
author, open_weight, variant, region, metric, usd_per_1m, context_length, effective_date`

- `metric` — `input` · `output` · `cache_read` · `cache_write`
- `variant` — quantization (`fp8`, `fp4`, …) for inference platforms; tier
  (`standard`, `batch`, `priority`) for cloud providers
- `model_key` — Hugging Face repo id for open-weight models, so the same model joins
  across platforms without fuzzy name matching
- All prices are **USD per 1,000,000 tokens**

## Sources

| Source | Auth | Coverage |
|---|---|---|
| OpenRouter | none | ~105 platforms, per-model per-provider pricing incl. quantization |
| AWS Bedrock Price List API | none | Per-region, plus batch / priority tiers OpenRouter does not expose |
| Azure Retail Prices API | none | Foundry Models meters |
| Google Vertex AI | _planned_ | Billing Catalog API needs a free API key |

Every platform below links to its own site where we could verify one resolves, and
to its OpenRouter page otherwise. The mapping lives in `data/current/providers.csv`.

<!-- BEGIN PLATFORMS -->
<details>
<summary><b>All 139 platforms</b> (number of models priced, where we track any)</summary>

[AI21](https://www.ai21.com/) · [AionLabs](https://www.aionlabs.ai/) (6) · [AkashML](https://akashml.com/) (11) · [Alchemy](https://openrouter.ai/provider/alchemy) (1) · [Alibaba](https://www.alibabacloud.com/) (37) · [Amazon Bedrock](https://aws.amazon.com/) (47) · [Amazon Nova](https://openrouter.ai/provider/amazon-nova) · [Ambient](https://openrouter.ai/provider/ambient) (2) · [Ant Digital](https://openrouter.ai/provider/antdigital) (1) · [Anthropic](https://www.anthropic.com/) (16) · [Anyscale](https://www.anyscale.com/) (2) · [Arcee AI](https://openrouter.ai/provider/arcee-ai) · [AssemblyAI](https://www.assemblyai.com/) · [AtlasCloud](https://www.atlascloud.ai/) · [Avian](https://avian.io/) · [AWS Bedrock](https://aws.amazon.com/bedrock/pricing/) (80) · [Azure](https://www.microsoft.com/) (68) · [Azure Foundry](https://azure.microsoft.com/en-us/pricing/details/ai-foundry/) (803) · [Baidu](https://intl.cloud.baidu.com/) (12) · [BaseTen](https://www.baseten.co/) (16) · [Black Forest Labs](https://bfl.ai/) · [Celeris](https://celeris.ai/) · [Cerebras](https://www.cerebras.ai/) (3) · [Chutes](https://chutes.ai/) (19) · [Cirrascale](https://www.cirrascale.com/) · [Clarifai](https://openrouter.ai/provider/clarifai) · [Claude Platform on AWS](https://www.anthropic.com/) (13) · [Cloudflare](https://cloudflare.com/) (9) · [Cohere](https://cohere.com/) (12) · [Confidential AI](https://confidential.ai/) (1) · [CoreWeave](https://coreweave.com/) (25) · [Cosine](https://openrouter.ai/provider/cosine) · [Crucible](https://openrouter.ai/provider/crucible) · [Crusoe](https://legal.crusoe.ai/) (10) · [Darkbloom](https://www.darkbloom.dev/) (12) · [Databricks](https://www.databricks.com/) · [Decart](https://cogito.decart.ai/) (1) · [Deepgram](https://deepgram.com/) · [DeepInfra](https://deepinfra.com/) (70) · [DeepSeek](https://deepseek.com/) (2) · [DekaLLM](https://docs.cloudeka.ai/) (2) · [DigitalOcean](https://www.digitalocean.com/) (15) · [Doubleword](https://doubleword.ai/) (11) · [ElevenLabs](https://elevenlabs.io/) · [FakeProvider](https://openrouter.ai/provider/fake-provider) · [Featherless](https://featherless.ai/) (13) · [Fireworks](https://fireworks.ai/) (16) · [Fish Audio](https://fish.audio/) · [Friendli](https://friendli.ai/) (5) · [GMICloud](https://gmicloud.ai/) · [Google](https://google.com/) (49) · [Google AI Studio](https://google.com/) (21) · [Groq](https://groq.com/) (6) · [HeyGen](https://www.heygen.com/) · [Hyperbolic](https://hyperbolic.ai/) (3) · [Inception](https://www.inceptionlabs.ai/) · [Inceptron](https://www.inceptron.io/) (6) · [Inferact vLLM](https://openrouter.ai/provider/inferact-vllm) (8) · [InferenceNet](https://inference.net/) (12) · [Infermatic](https://infermatic.ai/) · [Inflection](https://inflection.ai/) · [Inworld](https://inworld.ai/) (10) · [Io Net](https://io.net/) (5) · [Ionstream](https://ionstream.ai/) (2) · [Juice](https://tryjuice.ai/) (1) · [Krea](https://www.krea.ai/) (1) · [KT](https://openrouter.ai/provider/kt) (8) · [LangChain](https://www.langchain.com/) · [Liquid](https://www.liquid.ai/) (2) · [Makora](https://makora.statuspage.io/) (4) · [Mancer 2](https://mancer.tech/) · [Mara](https://www.mara.com/) · [Meta](https://www.facebook.com/) (6) · [Minimax](https://www.minimax.io/) (3) · [Mistral](https://mistral.ai/) (15) · [Modal](https://modal.com/) (17) · [ModelRun](https://www.modular.com/) (7) · [Modular](https://www.runmodelrun.com/) · [Moonshot AI](https://moonshot.ai/) (5) · [Morph](https://morphllm.com/) (9) · [Near AI](https://near.ai/) (4) · [Nebius](https://nebius.com/) · [Nex AGI](https://nex-agi.cn/) (3) · [NextBit](https://www.nextbit256.com/) (9) · [Novita](https://novita.ai/) · [Nscale](https://www.nscale.com/) · [Nvidia](https://www.nvidia.com/) · [Ollama](https://openrouter.ai/provider/ollama) · [OpenAI](https://openai.com/) (42) · [OpenInference](https://www.openinference.ai/) (1) · [Ornn](https://ornn.com/) (1) · [Parallel](https://parallel.ai/) · [Parasail](https://www.parasail.io/) (43) · [Pareto Inference](https://paretoinference.com/) (2) · [ParetoAlpha](https://paretoalphainference.com/) · [Particle AI](https://particle.ai/) (6) · [Pearl Research](https://pearlresearch.ai/) (8) · [Perceptron](https://www.perceptron.inc/) (2) · [Perplexity](https://perplexity.ai/) (5) · [Phala](https://redpill.ai/) · [Poolside](https://poolside.ai/) · [PrimaLabs](https://openrouter.ai/provider/primalabs) (7) · [PrimeIntellect](https://openrouter.ai/provider/prime-intellect) (16) · [Quiver](https://openrouter.ai/provider/quiver) · [Recraft](https://openrouter.ai/provider/recraft) · [Recursive](https://recursive.com/) · [Reflection](https://reflection.ai/) (1) · [Reka](https://reka.ai/) (13) · [Relace](https://www.relace.ai/) (8) · [Respan](https://respan.ai/) · [River](https://river.ai/) (9) · [Runway](https://runwayml.com/) · [Sail Research](https://www.sailresearch.com/) (7) · [Sakana AI](https://sakana.ai/) (4) · [SambaNova](https://sambanova.ai/) (4) · [ScaleDown](https://scaledown.ai/) (3) · [Seed](https://byteplus.com/) (3) · [SiliconFlow](https://siliconflow.com/) (36) · [Sourceful](https://www.sourceful.com/) · [Speechify](https://speechify.com/) · [Stealth](https://openrouter.ai/) · [StepFun](https://stepfun.ai/) (4) · [StreamLake](https://www.streamlake.ai/) (12) · [Subquadratic](https://subq.ai/) (1) · [Switchpoint](https://openrouter.ai/provider/switchpoint) · [Tencent](https://www.tencentcloud.com/) (5) · [Tenstorrent](https://tenstorrent.com/) (5) · [Thinking Machines](https://thinkingmachines.ai/) (2) · [Tinfoil](https://tinfoil.sh/) · [Together](https://www.together.ai/) (18) · [TypeSafe](https://typesafe.ai/) · [Unbiased](https://unbiased.ai/) · [Upstage](https://www.upstage.ai/) (3) · [Venice](https://venice.ai/) (7) · [VoyageAI by MongoDB](https://www.voyageai.com/) · [Wafer](https://www.wafer.ai/) (14) · [xAI](https://x.ai/) (6) · [Xiaomi](https://platform.xiaomimimo.com/) (3) · [Z.AI](https://z.ai/) (9)

</details>
<!-- END PLATFORMS -->

## Caveats

Read these before quoting a number.

- **Cheapest is not equivalent.** Providers differ in quantization, context window,
  throughput, rate limits and reliability. A 2× price gap is not automatically a 2×
  saving.
- **Azure meter names are heavily abbreviated** (`5.4 opt Dz 1M Tokens`). Meters that
  can't be parsed unambiguously are dropped rather than guessed at.
- **List prices only.** No committed-use discounts, negotiated rates or free tiers.
- Prices are collected automatically and may be wrong. **Verify with the provider
  before making a purchasing decision.** Not affiliated with any provider.

## Running it

```bash
python -m venv .venv && ./.venv/bin/pip install -r requirements.txt
./.venv/bin/python scripts/collect.py       # fetch raw payloads
./.venv/bin/python scripts/normalize.py     # normalize + append changes
./.venv/bin/python scripts/charts.py        # render README charts
./.venv/bin/python scripts/render_readme.py # inject tables
```

No API keys required.

## Development

CI owns everything under `data/` and `charts/` — it regenerates them every 6 hours
and commits. So local work should be **code-only commits**, branched from a freshly
fetched `origin/main`:

```bash
git fetch origin && git worktree add .worktrees/<name> -b <type>/<name> origin/main
```

If you ever hit a merge conflict in `prices.csv` or the raw JSON, do not resolve it
by hand — reset to origin and let the pipeline regenerate.

A healthy no-change run touches exactly two lines (the README timestamp and
`meta.json`). If a run with no price movement rewrites more than that, something
volatile is leaking into the archive; strip it in `stabilize()` rather than letting
it accumulate.

## License

Code: MIT. Data: CC BY 4.0 — attribution appreciated, corrections more so.
