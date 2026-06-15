# Data Handling and Security Policy

Internal business documents may contain customer names, commercial terms,
support tickets, and operational metrics. These documents must not be pasted
into public AI tools unless the content is sanitized and approved for external
processing.

Sensitive fields include personal identity information, access tokens, account
IDs, customer contract values, and unreleased product plans. When building AI
assistants, teams should minimize stored data, keep audit logs, and return
source citations so reviewers can verify answers.

For pilot projects, teams should use simulated data or approved sample data.
Production deployment requires access control, monitoring, fallback behavior,
and regular evaluation for hallucination, missing citations, and unsafe output.

