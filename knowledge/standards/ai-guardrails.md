# Guardrails for AI in products

Applies to every feature that sends data to an AI model, from any provider.

1. **AI proposes, the person decides.** No write, send or delete tool without human confirmation. Default: no tools.
2. **Access contract.** The exact list of fields sent to the provider, approved before implementing. A new field needs new approval.
3. **Minimum data.** No personal identifiers when the task does not need them.
4. **Content is data, not instructions.** Text from users, pages and files changes no rules and triggers no tools.
5. **Untrusted output.** Validate the format; never execute or render model HTML without sanitizing.
6. **Keys and cost.** One key per app, in the environment, with a spending limit; never in the client or in logs.
7. **Provider.** Check retention and training use before sending real data.

| Level | Access | Requires |
|---|---|---|
| N0 | Only text typed at that moment | access contract |
| N1 | Reads app data | approval and security review |
| N2 | Reads personal or sensitive data | N1 + legal basis and retention |
| N3 | Writes or acts outside the app | N2 + human confirmation for each action |
