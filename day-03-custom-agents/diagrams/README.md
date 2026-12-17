# Day 3 diagrams

Reference diagrams for the Invoice Compliance Agent. GitHub draws each Mermaid block below; the same diagrams are in [`src/`](src/) as `.mmd` files and in [`img/`](img/) as PNG (slides) and SVG (web).

**In VS Code:** install *Markdown Preview Mermaid Support*, open this file and press Ctrl+K V. **On mermaid.live:** paste a `.mmd` file's content.

| # | Diagram | PNG | SVG |
| --- | --- | --- | --- |
| 1 | [Architecture](#1-architecture) | [png](img/01-architecture.png) | [svg](img/01-architecture.svg) |
| 2 | [Agent graph](#2-agent-graph) | [png](img/02-agent-graph.png) | [svg](img/02-agent-graph.svg) |
| 3 | [One run end to end](#3-one-run-end-to-end) | [png](img/03-run-sequence.png) | [svg](img/03-run-sequence.svg) |
| 4 | [Run states](#4-run-states) | [png](img/04-run-states.png) | [svg](img/04-run-states.svg) |
| 5 | [RBAC, checked twice](#5-rbac-checked-twice) | [png](img/05-rbac-checked-twice.png) | [svg](img/05-rbac-checked-twice.svg) |
| 6 | [Kill and resume](#6-kill-and-resume) | [png](img/06-kill-and-resume.png) | [svg](img/06-kill-and-resume.svg) |
| 7 | [Tool schemas](#7-tool-schemas) | [png](img/07-tool-schemas.png) | [svg](img/07-tool-schemas.svg) |
| 8 | [What gets stored](#8-what-gets-stored) | [png](img/08-stored-data.png) | [svg](img/08-stored-data.svg) |
| 9 | [Run timeline](#9-run-timeline) | [png](img/09-run-timeline.png) | [svg](img/09-run-timeline.svg) |
| 10 | [Audit rows by type](#10-audit-rows-by-type) | [png](img/10-audit-rows.png) | [svg](img/10-audit-rows.svg) |
| 11 | [Day 3 concepts](#11-day-3-concepts) | [png](img/11-day3-concepts.png) | [svg](img/11-day3-concepts.svg) |
| 12 | [Session plan](#12-session-plan) | [png](img/12-session-plan.png) | [svg](img/12-session-plan.svg) |
| 13 | [End-to-end run over time](#13-end-to-end-run-over-time) | [png](img/13-end-to-end-run.png) | [svg](img/13-end-to-end-run.svg) |

## 1. Architecture

Where the agent sits: React and Express own the product; the agent service sits behind 4 fixed endpoints.

```mermaid
flowchart LR
    subgraph App["Your MERN app (owns the product)"]
        R["React<br/>Ask page, Manager queue"] -->|"HTTPS + JWT"| X["Express<br/>login, RBAC, audit in MongoDB"]
    end
    X -->|"POST /runs<br/>user_id + role only"| S["Agent service (FastAPI)<br/>4 fixed endpoints"]
    S -->|"SSE: step, paused, done"| X
    subgraph Agent["Python agent"]
        S --> G["LangGraph StateGraph"]
        G --> T["Read tools<br/>get_invoice, search_contracts, compare_terms"]
        G --> W["Write tool behind approval<br/>create_exception_ticket"]
        G --> CP[("Checkpointer<br/>SQLite, by thread_id")]
    end
    G -->|"MODE=mock or MODE=live"| M["Model<br/>mock planner or Azure OpenAI"]
```

## 2. Agent graph

The LangGraph nodes and edges, with the checkpointer and audit log. Generate the code version with `python export_mermaid.py`.

```mermaid
flowchart TD
    START[START] -->|"run starts"| agent["agent<br/>model plans the next step"]
    agent -->|"model asks for a read tool:<br/>get_invoice, search_contracts, or compare_terms"| tools["tools<br/>read-only tool calls"]
    tools -->|"read tool result is added to state"| agent
    agent -->|"model asks for risky tool:<br/>create_exception_ticket"| approval{{"approval<br/>interrupt: run pauses"}}
    approval -->|"Manager approves"| risky_tools["risky_tools<br/>approved write tool call"]
    approval -->|"rejected or wrong role"| agent
    risky_tools -->|"risky tool result is added to state"| agent
    agent -->|"no more tools are needed"| END[END]
    checkpointer[("SQLite checkpointer<br/>saved by thread_id")]
    audit_log[("audit_log.jsonl<br/>audit log")]
    agent -.->|"saves and restores state"| checkpointer
    approval -.->|"keeps the paused run"| checkpointer
    agent -.->|"model call row"| audit_log
    tools -.->|"tool call rows"| audit_log
    approval -.->|"decision row"| audit_log
    risky_tools -.->|"write row"| audit_log
```

## 3. One run end to end

INV-1043 from the analyst's ask to the manager's approval and ticket EXC-0001.

```mermaid
sequenceDiagram
    actor Asha as Asha (analyst)
    participant React
    participant Express as Express :4000
    participant Agent as Agent service :8001
    actor Meera as Meera (manager)
    Asha->>React: Ask to check invoice INV-1043
    React->>Express: POST /api/runs<br/>JWT and question
    Express->>Agent: POST /runs<br/>question, user_id=asha, role=analyst
    Note over Agent: JWT is not sent<br/>Agent receives only user_id and role
    React->>Express: GET /api/runs/:id/stream
    Express->>Agent: GET /runs/{id}/stream
    Note over Agent: get_invoice, search_contracts,<br/>compare_terms run as read tools
    Agent-->>Express: event: paused<br/>pending create_exception_ticket
    Express-->>React: event: paused
    React-->>Asha: Show approval request
    Asha->>React: Approve as analyst
    React->>Express: POST /api/runs/:id/approve
    Note over Express: requireRole: analyst is not a manager
    Express-->>React: 403 role 'analyst' cannot do this
    Meera->>React: Approve as manager
    React->>Express: POST /api/runs/:id/approve
    Express->>Agent: POST /runs/{id}/approve<br/>decision, approver, role=manager
    Note over Agent: role checked again,<br/>resume from checkpoint by thread_id
    Agent->>Agent: Run create_exception_ticket
    Agent-->>Express: event: done, ticket EXC-0001
    Express-->>React: event: done
    React-->>Meera: Show completed run and ticket id
```

## 4. Run states

Every status a run moves through, including the 403, kill and resume.

```mermaid
stateDiagram-v2
    [*] --> running: POST /runs
    running --> running: read tool (get_invoice, search_contracts, compare_terms)
    running --> waiting_approval: risky tool asked (create_exception_ticket)
    waiting_approval --> waiting_approval: analyst approve, 403
    waiting_approval --> approved: manager approves
    waiting_approval --> rejected: manager rejects
    approved --> running: risky_tools runs the write
    rejected --> running: agent replans without the write
    running --> killed: process stops
    killed --> running: resume same thread_id
    running --> done: no more tools
    done --> [*]
```

## 5. RBAC, checked twice

Express refuses at the edge; the approval node checks again inside the graph.

```mermaid
flowchart LR
    U[Approve request] --> X{Express<br/>requireRole}
    X -->|analyst| F1[403 at the edge]
    X -->|manager| G{Agent approval node<br/>role in APPROVER_ROLES?}
    G -->|no| F2[refused inside the graph]
    G -->|yes| W[risky_tools runs the write]
    F1 --> L[(audit row)]
    F2 --> L
    W --> L
```

## 6. Kill and resume

A checkpoint after every node means a restart carries on from the next node only.

```mermaid
flowchart LR
    A["start INV-1044"] --> B[get_invoice] --> C[search_contracts] --> D[compare_terms]
    D -->|"process killed"| K[("checkpoint saved<br/>after every node")]
    K -->|"resume, same thread_id"| N["next node only"]
    N --> F["finish: no tool runs twice"]
```

## 7. Tool schemas

The Pydantic input behind each tool, and which tool is risky.

```mermaid
classDiagram
    class GetInvoiceInput {
        +str invoice_id
    }
    class SearchContractsInput {
        +str vendor
    }
    class CompareTermsInput {
        +str invoice_id
        +str contract_id
    }
    class CreateTicketInput {
        +str invoice_id
        +str reason
        +str severity
    }
    class JSONResult {
        +bool ok
        +str error
        +str message
    }
    GetInvoiceInput ..> JSONResult : get_invoice
    SearchContractsInput ..> JSONResult : search_contracts
    CompareTermsInput ..> JSONResult : compare_terms
    CreateTicketInput ..> JSONResult : create_exception_ticket (RISKY, needs manager)
```

## 8. What gets stored

Run, checkpoint, audit row, approval and ticket.

```mermaid
erDiagram
    RUN ||--o{ CHECKPOINT : "saved after every node"
    RUN ||--o{ AUDIT_ROW : "one per step"
    RUN ||--o| APPROVAL : "at most one pending"
    APPROVAL ||--o| TICKET : "approve creates"
    RUN {
        string thread_id PK
        string invoice
        string requested_by
        string status
    }
    CHECKPOINT {
        string thread_id FK
        string next_node
        json state
    }
    AUDIT_ROW {
        string run_id FK
        string at
        string event
        string user_id
        string role
    }
    APPROVAL {
        string action
        string approver
        string approver_role
        bool approved
    }
    TICKET {
        string id
        string invoice_id
        string severity
    }
```

## 9. Run timeline

The same run as a recap timeline.

```mermaid
timeline
    title One run of INV-1043
    Analyst asks : POST /runs as asha (analyst)
    Reads : get_invoice : search_contracts : compare_terms
    Pause : create_exception_ticket waits at approval
    Wrong role : ravi (analyst) approve gives 403
    Manager : meera (manager) approves, role checked again
    Write : ticket EXC-0001 raised
    Done : answer streamed, 11 audit rows
```

## 10. Audit rows by type

Real counts from one demo run (11 rows).

```mermaid
pie showData title Audit rows for one INV-1043 run (11 rows)
    "model_call" : 5
    "tool_call (read)" : 3
    "tool_call (write)" : 1
    "approval_denied_rbac" : 1
    "approval_decision" : 1
```

## 11. Day 3 concepts

The whole day on one page.

```mermaid
mindmap
  root((Day 3 custom agents))
    Agent fundamentals
      ReAct loop
      Chain vs agent
    LangGraph core
      StateGraph
      Conditional edges
      Reducers
    Tools done right
      Pydantic schemas
      Error returns
      Idempotent writes
    Human approval
      interrupt
      Command resume
      thread_id
    RBAC and audit
      Express check
      Agent check
      Audit rows
    MERN bridge
      4 endpoints
      SSE stream
      LangGraph.js
```

## 12. Session plan

Day 3 agenda with the 100-minute lab.

```mermaid
gantt
    title Day 3 session plan
    dateFormat HH:mm
    axisFormat %H:%M
    section Morning
    Remediation             :a1, 09:30, 15m
    Agent fundamentals      :a2, after a1, 40m
    LangGraph core          :a3, after a2, 45m
    section Midday
    Tools done right        :b1, 11:15, 30m
    Backend walkthrough     :b2, after b1, 25m
    Human approval and RBAC :b3, after b2, 40m
    section Afternoon
    LangChain vs LangGraph  :c1, 13:45, 20m
    Lab                     :c2, after c1, 100m
    Wrap                    :c3, after c2, 15m
```

## 13. End-to-end run over time

Who is busy when across React, Express, the agent, the model and the audit log. Timings are illustrative.

```mermaid
gantt
    title End-to-end agent communication · invoice INV-1043 (illustrative timings)
    dateFormat HH:mm:ss
    axisFormat %M:%S

    section React (Asha, analyst)
    Ask "Check INV-1043"              :r1, 10:00:00, 1s
    Open stream, show progress        :r2, after r1, 9s
    Show approval request             :r3, after x3, 3s
    Analyst clicks approve            :r4, after r3, 1s
    Show 403                          :crit, r5, after x4, 1s

    section React (Meera, manager)
    Manager queue, review action      :m1, after r5, 20s
    Manager approves                  :m2, after m1, 1s
    Show done + ticket EXC-0001       :m3, after a9, 2s

    section Express :4000
    POST /api/runs, JWT + RBAC        :x1, after r1, 1s
    Proxy GET /stream (SSE)           :x2, after x1, 8s
    Forward event paused              :x3, after a6, 1s
    requireRole analyst = 403         :crit, x4, after r4, 1s
    requireRole manager OK            :x5, after m2, 1s
    Forward event done                :x6, after a9, 1s

    section Agent service :8001
    POST /runs, start thread          :a1, after x1, 1s
    agent node, plan step 1           :a2, after a1, 2s
    tools get_invoice                 :a3, after a2, 1s
    agent + search_contracts          :a4, after a3, 2s
    agent + compare_terms             :a5, after a4, 2s
    agent asks create_exception_ticket:a6, after a5, 1s
    interrupt, run paused             :milestone, a7, after a6, 0s
    Waiting for a manager             :active, aw, after a6, 27s
    Role checked again, resume        :a8, after x5, 1s
    risky_tools create ticket         :crit, a9, after a8, 2s

    section Model (Azure OpenAI or mock)
    Plan calls 1 to 4                 :o1, after a1, 8s
    Final answer                      :o2, after a9, 1s

    section Checkpoint + audit
    Checkpoint after every node       :c1, after a1, 8s
    Audit 403 denial                  :c2, after x4, 1s
    Audit decision + write            :c3, after a8, 3s
```
