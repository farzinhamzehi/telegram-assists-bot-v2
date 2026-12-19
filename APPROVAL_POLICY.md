# CodeHub Human Approval & Publishing Policy (`APPROVAL_POLICY.md`)

> **Zero-Tolerance Rule:** The agent **MUST NEVER** publish any message, photo, video, or media group to Telegram without explicit, unambiguous human approval for **that exact version** and **that exact action**.

---

## 1. Mandatory 10-Item Approval Package

Before requesting approval, the agent must present all 10 items clearly to the user:

1. **Post Title** (internal working title + slug)
2. **Post Category** (from the 9 pillars + template used)
3. **Target Audience** (`Beginner` | `Intermediate` | `Professional`)
4. **Complete Final Telegram Text** (exact text/HTML to be sent, with character count)
5. **All Images and Videos** (file paths + visual preview)
6. **Sources and References** (verified primary URLs)
7. **Quality Review Results** (summary of `review.md` checks: facts, Persian, links, limits)
8. **Final Telegram Preview** (how it will appear in Telegram)
9. **Intended Destination** (channel username/chat ID, e.g., `@codeeehub`)
10. **Intended Publication Action** (e.g., `sendPhoto` / `sendMessage` / `sendMediaGroup`)

---

## 2. What Does NOT Count as Approval

The following phrases **MUST NEVER** be treated as publication approval:
- *"Looks good."* / *"خوبه"*
- *"Continue."* / *"ادامه بده"*
- *"Fix this."* / *"اینو اصلاح کن"*
- *"Prepare the next one."* / *"بعدی رو آماده کن"*
- *"Nice draft."* / *"پیش‌نویس خوبیه"*

**Only an explicit authorization** such as *"Approved to publish to @codeeehub"* or *"تایید می‌کنم، منتشرش کن"* for the presented version authorizes execution.

---

## 3. Version Integrity & Invalidation

1. Every approval package computes a **SHA-256 content+media hash** over:
   - `chat_id`
   - `parse_mode`
   - exact `text` / `caption`
   - ordered list of media file paths and their SHA-256 file digests
2. If **any** character of the text, destination, or media file changes after approval, **the prior approval is immediately invalidated**, the draft must return to review, and a fresh approval package must be presented.
3. Approval for one post **never** authorizes any future post or follow-up post.

---

## 4. Safe Execution & Timeout Handling

- Credentials (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`) must **never** be hardcoded in scripts, skills, or git-tracked files. Read them strictly from environment variables or secure runtime input (`request_secret`).
- Initially support only the required publishing operations (`sendMessage`, `sendPhoto`, `sendVideo`, `sendMediaGroup`). Do **not** implement auto-scheduling, deletion, editing, forwarding, or pinning unless explicitly requested.
- **Timeout Safety:** If a Telegram API request times out or fails with an ambiguous network error, **do NOT automatically retry**. Report the uncertain state to the user and verify whether the message was already delivered before any retry.
- Never claim publication succeeded without a verified `ok: true` Telegram API response containing `result.message_id`.
