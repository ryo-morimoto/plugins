# Output

In the user's language, one short record a person can paste and act on. Usually under 40 lines.

1. **What can and cannot be said now**, in one or two sentences.
2. **The claims**, each on its own line: what was said, what was observed, and where they disagree with each other.
3. **Open hypotheses**, the top two or three, each with its cheapest test and what the result would mean (request: the options, including doing nothing and workarounds the tool already has). When a word has several readings, tie a hypothesis to each.
4. **Questions** for the reporter, ready to send, the most telling first.
5. **Drafted judgment** with its reason, marked as a draft, and what a human must decide.

The fields in the other files tell you what to look for. Do not print them: no field whose value is "unknown", "not run" or "none", no stage numbers or field names. Print the full TOML record, all fields, only when the user asks for it or the repository already keeps such records.

Rules:

- Quote the issue sparingly (a sentence or two) with its URL; summarise the rest.
- Refer to people by role (reporter, maintainer), not by name.
- Mark every inference as an inference.
- If you checked code or re-ran something, say exactly what, at which version.
