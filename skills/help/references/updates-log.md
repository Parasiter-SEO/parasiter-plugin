# What was updated in PARASITER — the update log (№142)

Every plan, Free included. Start phrases: "updates", "what was updated?", "what's new in the plugin", "update log", "changelog", "what came out in the last 3 weeks", the same in any language ("обновления", "что обновилось?", "що оновилось?").

1. Call `updates_log` with `plugin_version` = this plugin's installed version (`.claude-plugin/plugin.json`, two levels above this skill's folder) and `days` from the question (default 21, up to 90). One version named ("what was in 0.94?") → `version`.
2. No server tools or no key → read `CHANGELOG.md` in the plugin root. It ends with the installed version, so say: "This is the log up to your version; newer updates are on the page". Never list updates from memory.
3. Show, newest first, in the working language — a short list, one block per version:
   `**0.94.0 · 21 Dec** — <what it gives, one line per point>`, and what to say to try it when the log names a phrase. Keep phrases and commands exactly as in the log. `installed: false` → mark the version **new for you**.
4. Then, only if `not_installed_yet` is above 0: "You're on X, the latest is Y" and `how_to_update`. Up to date → one line "You have the latest version".
5. Last line: the same log for sharing — `page` (the public page, also `/updates` in @parasiter_bot).

"Text for a friend / for WhatsApp" → the same list as plain text without Markdown tables, ready to copy.

This is the log of the plugin. New platforms, Rumer's news and market analysis are `platform-feed` ("what's new?"); "what's new?" shows recent releases there too.
