---
description: Identify which Discourse AI settings, agents and language models a feature depends on and why it might not work.
---
# How Discourse AI fits together

Discourse AI adds topic summaries, writing help, AI answers in search, a chatbot, spam detection and more. Its settings are spread over several admin pages, and a feature can look switched on without doing anything. This page explains the parts and how they connect, so you can tell what a setting does, follow older Meta threads, and work out why a feature isn't working.

This draft covers the admin settings. We've checked the admin API on Koloki Demo and the Discourse AI source. We still need to check what members see.

**Who this is for:** Forum administrators deciding which AI features to switch on. It does not cover setting up an account with an AI provider, or what providers charge.

## The five parts

- **LLM:** one connection to one model at an AI provider, such as Anthropic, OpenAI, Google or OpenRouter. It records the provider and model, the address requests go to, and how much text the model can take in and send back. Discourse includes presets for current models, so you rarely type these details yourself. LLMs are listed at <code data-forum-path>/admin/plugins/discourse-ai/ai-llms</code>.
- **AI Secret:** a provider's API key, stored once under a name, so several LLMs can share one key. Secrets are at <code data-forum-path>/admin/plugins/discourse-ai/ai-secrets</code>.
- **Agent:** a set of instructions for the AI (its system prompt), an LLM, optional tools such as forum search, optional uploaded documents, and the groups allowed to use it. Every AI feature runs through an agent. Discourse includes built-in agents for its features; Koloki Demo listed 44. Agents are at <code data-forum-path>/admin/plugins/discourse-ai/ai-agents</code>.
- **Module and feature:** a module is one area, such as summarisation or the AI helper, and one site setting switches it on. Each module has one or more features, and some features also have a setting of their own. The Features page, at <code data-forum-path>/admin/plugins/discourse-ai/ai-features</code>, lists them all.
- **Default LLM:** the site setting `ai_default_llm_model`, which names the LLM an agent uses when it has none of its own.

### Agents used to be called personas

Discourse called agents "personas" from November 2023 until 10 March 2026, when it renamed them in [pull request 38319](https://github.com/discourse/discourse/pull/38319). Meta threads, guides and plugin notes written before then say "persona" or "AI persona". Read it as "agent": it is the same thing. Old admin links to `/admin/plugins/discourse-ai/ai-personas` now redirect to the agents page.

## What a feature needs to work

A feature only does something when all of these are true:

1. Its module is switched on.
2. If the feature has a setting of its own, that setting is on too. Gists in summarisation, and each embeddings feature, work this way.
3. Its agent allows the right people to use it. Some features, such as the AI helper's writing tools, are only offered to members of the agent's allowed groups.
4. It has an LLM: one chosen for its module where the module has that option, otherwise its agent's own LLM, otherwise the default LLM.

On Koloki Demo, none of the built-in agents had an LLM of their own, so every agent-based feature depended on the default LLM. **Setting a default LLM is the step that makes most features usable.**

Discourse enforces part of this order itself. It refuses to switch on summarisation, the AI helper or translation until a default LLM is set. Spam detection needs an LLM chosen in its own settings. Embeddings need an embedding model, translation needs at least one content language, and image captions need an LLM that can read images.

### A feature's "enabled" flag is not the whole story

The Features page is built from an admin API that reports each feature's own state. On Koloki Demo, with every module off and no LLM configured, that API still reported topic summaries and most AI helper features as enabled. Read a feature's "enabled" as "would run if its module were on and it had an LLM". Check the module's setting, and the LLM listed for the feature, as well.

## Which module does what

| You want | Module | Switched on by |
| --- | --- | --- |
| Summaries of long topics, and short gists | `summarization` | `ai_summarization_enabled`; gists also need `ai_summary_gists_enabled` |
| Writing help in the composer: proofreading, title suggestions, explanations, translation | `ai_helper` | `ai_helper_enabled` |
| AI answers in search ("Ask AI") | `search` | `ai_ask_ai_enabled` |
| A chatbot members can talk to | `bot` | `ai_bot_enabled`, plus at least one agent that can chat |
| Checking new posts for spam | `spam` | the spam settings at <code data-forum-path>/admin/plugins/discourse-ai/ai-spam</code>, which choose an LLM and switch on `ai_spam_detection_enabled` |
| Related topics and searching by meaning | `embeddings` | `ai_embeddings_enabled`, after choosing an embedding model |
| Automatic translation of posts | `translation` | `ai_translation_enabled`, after setting `content_localization_supported_locales` |

You can find each of these settings by searching for its name in the admin site settings. Spam detection has its own settings page, so change it there rather than switching `ai_spam_detection_enabled` directly.

## What switching on the bot does

The bot lets members talk to agents by private message, in chat, or by mentioning them. An agent becomes a chatbot when it is enabled, allows at least one of those ways to reach it, and has a bot user.

On Koloki Demo, switching on `ai_bot_enabled` turned every enabled chat agent into a chatbot straight away: twelve built-in agents, including Forum Helper, Discourse Helper, SQL Helper and Settings Explorer. None had an LLM of its own, so all would use the default LLM, and all but two were open to the `trust_level_0` group, which includes every signed-in member. The two exceptions were Admin Assistant, limited to admins, and Web Artifact Creator, limited to staff.

Before you switch the bot on for real members, decide which agents they should see. On the agents page, disable the ones you don't want, then set the allowed groups and LLM of the ones you keep. Agents differ in what they can do: some have tools that reach beyond your forum, so check each agent's tools before you open it to members.

## How ask.discourse.org works

[Ask Discourse](https://ask.discourse.org) answers questions about running Discourse. On 6 December 2026 its public statistics showed 6 topics but 181,844 posts, which fits a site where nearly all the activity is private conversations with a bot. Its exact agent setup is not published.

The built-in Discourse Helper agent follows the same idea: its only tool searches meta.discourse.org, and its instructions tell it to support every answer with search results. To build something similar for your own community, switch on the bot and keep one agent, such as Forum Helper, which searches your own forum. Give it an LLM and the groups who should use it, and disable the other chat agents. This combination has not yet been tested end to end on Koloki Demo.

## Moving to a newer model

Features, agents and the default LLM setting refer to an LLM by its ID, not by its model name. To move to a newer model from the same provider, edit the existing LLM's model rather than creating another LLM: everything that uses it moves at once.

The LLM editor also lets you change an existing LLM's provider, but its key, address and provider settings then all have to change with it. It is usually clearer to create a new LLM for the new provider, test it, make it the default, and update any agents or spam settings that name the old one.

## Treat AI admin data as sensitive

Discourse's admin API can return stored keys in plain text. On Koloki Demo in November 2026, the LLM list returned the API key of an LLM that had its own key. In the Discourse AI source, viewing a single AI Secret returns its key unmasked. If you script your AI setup, do not save these responses, and use a tool that leaves keys out.

## From the command line

Koloki's command-line tool, [dsc](https://dsc.koloki.co/), will report all of this for one forum or many. `dsc ai status <forum>` shows each module and feature's real state, the agent and LLM behind it, and what is missing. It is not yet in a released version of dsc.

## Official references

- [Discourse AI plugin](https://meta.discourse.org/t/discourse-ai/259214)
- [Discourse AI - AI bot](https://meta.discourse.org/t/discourse-ai-ai-bot/266012)
- [AI bot - Agents](https://meta.discourse.org/t/ai-bot-agents/306099)
- [New feature page and customizable prompts in Discourse AI](https://meta.discourse.org/t/new-feature-page-and-customizable-prompts-in-discourse-ai/376775)
- [Renaming AI Persona to AI Agent](https://meta.discourse.org/t/renaming-ai-persona-ai-agent/368198)
- [Setting up spam detection in your community](https://meta.discourse.org/t/setting-up-spam-detection-in-your-community/300427)

**Targets Discourse:** `2026.12.0-latest`.
