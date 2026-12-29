# Research Notes: GitHub Secret Scanning Expands to Anthropic OAuth Tokens and Baseten API Keys

- **Slug:** `github-secret-scanning-anthropic-baseten`
- **Category:** `Software Development & Programming`
- **Target Audience:** `Beginner`
- **Credibility Status:** `Confirmed`
- **Original Publication Date:** `2026-12-26`
- **Event Date:** `2026-12-26`
- **Template Suggestion:** `Breaking Tech News`

---

## Verified Facts (Separated from Analysis)

| Claim | Primary Source URL | Cross-Check URL |
| :--- | :--- | :--- |
| On December 26, 2026, GitHub announced new secret scanning detectors for Anthropic, Baseten, LogicMonitor, and Stone Pagamentos S.A. | https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/ | https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns |
| New Anthropic detectors cover three OAuth credential types: `anthropic_oauth_access_token`, `anthropic_oauth_client_secret`, and `anthropic_oauth_refresh_token`. | https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/ | https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns |
| All three Anthropic OAuth detectors are enabled in **push protection by default** (blocking commits containing these secrets before push when push protection is enabled). | https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/ | https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns |
| Baseten joined GitHub's secret scanning partnership program (`baseten_api_key`): when a Baseten API key is found in a public repository, GitHub notifies Baseten so the key can be revoked or rotated. | https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/ | https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns |
| Additional detectors added in the same update: LogicMonitor SCIM token (`logicmonitor_scim_token`) and Stone Pagamentos S.A. transactional PRD API key (`transactional_prd_api_key`). | https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/ | — |
| These updates are free for all public repositories and available for organization-owned private and internal repositories with GitHub Secret Protection. | https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/ | — |

---

## Analysis (Separated from Facts)

- **Why It Matters for Developers (especially Beginners):** As developers build AI agents, MCP integrations, and LLM-powered apps, hardcoding OAuth tokens or inference API keys in `.env` files or source code and accidentally running `git push` is one of the most common security mistakes. Default push protection stops Anthropic OAuth leaks *before* the commit lands on GitHub, while partner alerts for Baseten reduce the window of exposure if a key reaches a public repo.
- **Ecosystem Context:** GitHub already supported `anthropic_api_key`; expanding to `anthropic_oauth_access_token`, `anthropic_oauth_client_secret`, and `anthropic_oauth_refresh_token` reflects the shift from static API keys toward OAuth-based agent/app integrations.

---

## Caveats & Unknowns

- **Push Protection Requirement:** Push protection blocks commits *when push protection is enabled* on the repository or user/org settings; it does not retroactively revoke already-leaked tokens in git history unless the developer rotates them.
- **Private Repositories:** Free coverage applies to public repositories; private and internal repositories require an organization license for GitHub Secret Protection.
