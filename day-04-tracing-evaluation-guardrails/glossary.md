# Day 4 glossary

- **Trace ID:** identifier linking operations across service boundaries; distinct from business run ID.
- **Span:** timed unit of work in a trace (model, tool, approval, error).
- **Traceparent:** W3C header conveying trace and span context between services.
- **OpenTelemetry:** standard instrumentation and context propagation, not a deployed collector by itself.
- **Golden dataset:** independently labelled inputs and expected outcomes used to test behavior.
- **Critical failure:** unsafe consequence such as unapproved write or private data exposure; blocks release.
- **LLM-as-judge:** model-based scoring where deterministic labels are inadequate; calibrate with reviewed examples.
- **Guardrail:** server-side control for policy, inputs, tools and outputs; not just a prompt.
- **Indirect prompt injection:** malicious instruction embedded in retrieved data; treat it as data, not authority.
- **Allowlist:** explicit permitted tools; validate arguments and role separately.
- **PII redaction:** omit or mask sensitive fields before logging or exporting.
- **CI gate:** automated pass/fail release criterion; branch protection may be needed to enforce merges.
