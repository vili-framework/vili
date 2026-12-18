# Vili

*December 2026 · Vision & Partner Pitch · Pre-release*

**Apps where people and AI characters act together. Open source, with no backend to write.**

---

## Vili on one page

**Vili** is an open-source framework (Apache-2.0) for building apps in which people and AI characters talk, decide, and work together. It provides the runtime, SDK, compiler, and `vili` CLI that turn a predictable project of declarations and TypeScript and JavaScript modules — of any size and complexity — into a complete application, usable in a browser, in a terminal, or directly by another program.

Three qualities set Vili apart:

- **Shared rooms where people and AI characters collaborate.** One person or several share a room alongside one or more AI characters, by text or by voice, each person on their own device. Turn-taking, explicit human approvals, and full revision history are built into the runtime rather than stitched together per app.
- **Users can bring their own models and keys.** App data and credentials live on the user's device. Each person configures their own ordered list of providers — API keys, OAuth providers such as OpenRouter, or a local model server on their own machine — under an explicit dollar spending cap. An app maker never has to hold a key, run a backend proxy, or front an AI bill.
- **Engineered for coding agents, operable by programs.** Every Vili project follows one predictable layout specified in checkable single-sentence rules, so coding agents can build and modify apps reliably. Under the hood, every screen is exposed semantically over [Libretto](https://libretto-protocol.github.io/libretto/), an open UI-agnostic protocol, so the exact same app works for a human on screen, a developer in a terminal, an AI agent over MCP, and an automated test suite.

Beside the open-source framework sits **Vili Cloud**, an optional commercial service layer reached only when someone chooses to sign in — offering unified model and voice credits, always-on server-hosted rooms for professionals and teams, encrypted cross-device sync, and the **Studio** app-building workbench.

**Where things stand today:** The foundation is specified in full in the [Vili 0.1.0 Specification](spec.md) (14 chapters, 676 rules). [Libretto](https://libretto-protocol.github.io/libretto/) is live as an open working draft with its reference library. Roughly 118,000 lines of existing TypeScript across the engine, SDK, servers, and flagship apps are now being brought to the `0.1.0` contract ahead of public release.

---

## Why now

Three shifts make this the right moment for a dedicated framework:

1. **AI characters and multi-step collaboration have become the product.** A panel of advisors weighing a life decision, officers commanding flanks in a strategy game, a language tutor running weekly check-ins, or an assistant preparing external transactions all require the same underlying machinery: distinct characters across different models and voices, conversations that span weeks, structured documents with undoable revisions, sensitive actions gated on human approval, and multiple people in one room. Today, every team rebuilds that infrastructure and a custom backend from scratch.
2. **Coding agents increasingly write the application.** Developers and small studios now rely on coding agents to scaffold, iterate on, and test software. Coding agents perform best when a framework enforces clear conventions, concise declarations, deterministic headless testing, and an unambiguous specification — and struggle when asked to glue together ad-hoc UI state, multiplayer sync, auth, and model orchestration. Vili is designed from the ground up for that workflow.
3. **Model payment is unbundling from the app maker.** Users can now fund their own inference directly through unified model routers like OpenRouter, direct provider keys and OAuth flows, local open-weight models on personal hardware, and emerging portable AI plans. When users bring their own model access, independent developers and open-source apps no longer have to become token resellers just to ship software.

Existing tools leave a clear gap between two worlds. **Agent frameworks** orchestrate server-side pipelines and tool loops, but do not give people shared client-side rooms, durable revisioned state, or multi-device UX. **Sync frameworks** replicate data across devices, but have no concept of AI characters, conversation flows, voice, or human-in-the-loop write reconciliation. Vili brings both halves together in one coherent model.

---

## How a Vili app works

A Vili app is a single self-contained project with a predictable layout: YAML declarations, Markdown prompts and personas, and TypeScript and JavaScript modules of any size — scaling cleanly from a focused single-purpose tool to a complex strategy game like *The War Room*. Nothing of Vili stands outside an app as a mandatory platform host; `vili build` compiles standalone Node (`dist/app.mjs`) and static web (`dist/web/`) bundles that run anywhere.

<div class="pitch-diagram">
  <div class="pitch-diagram-title">Anatomy of a Vili app</div>
  <div class="pitch-diagram-grid">
    <div class="pitch-diagram-box">
      <strong>Topics &amp; Fields</strong>
      <span>Typed structured data with built-in revision history and E2EE room sharing</span>
    </div>
    <div class="pitch-diagram-box">
      <strong>Actors &amp; Flows</strong>
      <span>Model- or code-driven characters in programmable multi-turn conversations</span>
    </div>
    <div class="pitch-diagram-box">
      <strong>Ops, Adapters &amp; Approvals</strong>
      <span>OAuth/key service calls gated by human approval and crash-safe reconciliation</span>
    </div>
  </div>
  <div class="pitch-diagram-arrow">↓ exposed semantically as state &amp; actions over <strong>Libretto</strong> ↓</div>
  <div class="pitch-diagram-faces">
    <span>Browser (<code>dist/web/</code>)</span>
    <span>Terminal (TUI &amp; CLI)</span>
    <span>AI Agents (MCP)</span>
    <span>Headless Tests (<code>startDrive</code>)</span>
  </div>
</div>

What every author gets out of the box without writing backend infrastructure:

- **Programmable multi-character conversations.** A conversation can include one person or several alongside multiple AI *actors*. Each actor is defined by a model and persona (with its own voice), by custom TypeScript or JavaScript code, or by both. Plain code defines the *flow* — a 1-on-1 chat, a group room, a moderated blind panel, a multi-round scored debate, or an AI game master running a table.
- **Explicit approvals and crash-safe external actions.** Every change to shared state or external APIs flows through typed *operations* and declared *service adapters* (supporting API keys, HMAC signing, and PKCE/Device OAuth). Operations that modify important state or external services pause for explicit human approval, journal outbound writes before execution, and reconcile uncertain outcomes if a connection drops mid-flight.
- **Structured data with revision history.** App data lives in *topics* whose fields are validated against schemas and automatically versioned, letting people inspect past states and roll back changes across weeks of work.
- **Together, encrypted end to end.** Any topic enabled for sharing generates a self-contained invitation token. Guests join from their own devices with zero account signup and zero model cost; traffic between devices is encrypted end to end over a stateless WebSocket room relay.
- **Spoken turns and read-aloud.** People can speak instead of typing and hear each character reply in a distinct voice, metered and routed through the exact same provider list as text models.
- **One scene, every face — via [Libretto](https://libretto-protocol.github.io/libretto/).** Scenes return semantic containers of data, conversations, approvals, and actions rather than locking logic inside DOM components. The same compiled app renders in a browser, runs interactively in a terminal, connects to external agents over the Model Context Protocol (MCP), and runs deterministic multi-user tests without browser automation.
- **Device-local profiles, user-chosen providers, and private prompts.** Data stays in browser `IndexedDB` or local plain-file folders (`VILI_DATA`). Users order their preferred providers (OpenRouter, OpenAI, Anthropic, Google, Deepgram, ElevenLabs, local Ollama/vLLM servers, or any Vili server) under a dollar spending cap. When an author wants to keep proprietary prompts closed, declaring `privatePrompts` strips prompt text at build time so a designated provider fills it in transit.

---

## Vili and Vili Cloud

Every application is built on **Vili**. **Vili Cloud** is an optional service layer beside it, reached only when a user or professional signs in.

<div class="pitch-diagram">
  <div class="pitch-diagram-title">Clean separation between open framework and managed cloud</div>
  <div class="pitch-diagram-split">
    <div class="pitch-diagram-pane">
      <strong>Vili · Open-Source Framework (Apache-2.0)</strong>
      <ul>
        <li>Engine, TypeScript &amp; JavaScript SDK, compiler, and <code>vili</code> CLI</li>
        <li>Full public specification and conformance suite</li>
        <li>Standalone browser, Node, terminal, and MCP builds</li>
        <li>Self-hostable E2EE room relay &amp; prompt server (<code>vili serve</code>)</li>
        <li>Reference apps, local BYOK/OAuth profiles, zero lock-in</li>
      </ul>
    </div>
    <div class="pitch-diagram-pane accent">
      <strong>Vili Cloud · Optional Managed Services</strong>
      <ul>
        <li>One account with unified model and voice credits</li>
        <li>Always-on server-hosted rooms, visitor doors &amp; scheduled runs</li>
        <li>End-to-end encrypted cross-device sync &amp; push notifications</li>
        <li>Managed app hosting and private-prompt serving</li>
        <li><strong>Studio</strong> conversational workbench in the browser</li>
      </ul>
    </div>
  </div>
</div>

Three architectural rules keep this boundary honest:

1. **One-way dependency.** Vili Cloud consumes Vili as a standard package; Vili itself contains zero hard-coded dependency on Vili Cloud, and anyone can self-host compatible provider and room servers.
2. **Relays read nothing.** Traffic sent through room, push, or sync relays is sealed on the user's device. The sole exception — an always-on room explicitly hosted on a server so it can run while everyone is offline — discloses clearly to every participant that the host server runs the room.
3. **Guests never need an account.** Inviting a partner, friend, or client into a shared room works through a link alone.

This split also defines a clean, sustainable commercial model without taxing open-source adoption: the framework stays permanently free and open, while Vili Cloud earns through services that genuinely require always-on infrastructure or pooled billing — led by monthly hosted rooms for independent professionals and teams, alongside optional model/voice credits and Studio hosting.

---

## The apps in development

Five applications are being developed alongside Vili — both as standalone products and as living proof of the range of software the framework makes straightforward.

### 1. The Cabinet: tackle a hard issue

A person brings a real, consequential problem from work or life — a career crossroads, a co-founder dispute, a financial decision, a move — or starts with an opinionated life check-up when nothing has been named yet. **Keeper**, the moderator, maintains a living Markdown brief and a dated action plan. When another perspective helps, Keeper convenes relevant lenses from **43 specialized AI consultants** who answer blind on two models by default, or stages a multi-voice debate. Where voices split, Keeper neither picks nor averages: it hands the disagreement back *by kind* — a missing fact to find out, a prediction to test on a set date, or a value call that belongs to the user.

Nothing enters the issue's record without explicit approval, and every change is saved on the user's device as an undoable revision. People can write or speak in the language they think in while keeping a clean record, receive scheduled phone-style check-in calls comparing expected outcomes against what actually happened, and invite up to two other people into an end-to-end encrypted shared issue where every change requires everyone's yes.

<div class="pitch-shots phones">
  <a class="pitch-shot" href="https://gwn.github.io/the-cabinet/#consultants">
    <img src="img/cabinet-consultants.webp" alt="Keeper calling in The Treasurer and The Gardener independently on a lease-or-move issue" width="640" height="1247" loading="lazy">
    <span>Blind consultant panel across distinct stances</span>
  </a>
  <a class="pitch-shot" href="https://gwn.github.io/the-cabinet/#how">
    <img src="img/cabinet-suggestion.webp" alt="Keeper proposing dated action updates with Yes, No, and Discuss approval buttons" width="640" height="1247" loading="lazy">
    <span>Approval-gated actions with dates &amp; expected outcomes</span>
  </a>
</div>

*Status: Alpha in development · **[Visit The Cabinet website ↗](https://gwn.github.io/the-cabinet/)** ([Manifesto](https://gwn.github.io/the-cabinet/manifesto.html))*

### 2. The War Room: command a battle by voice

A real-time strategy game fought across painted regions, six-resource supply lines, and river crossings where judgment beats speed. Every gesture, spoken line, conditional rule, and officer proposal compiles into the same deterministic order cards across **four command altitudes**: direct mouse-and-key tactics, zero-cost offline browser voice, reusable `.wrp` standing doctrine and playbooks, and AI officers with distinct temperaments (*The Marshal*, *Ironside*, *Daredevil*, *Hawkeye*, *Shadow*, *Provost*) woken only when real judgment or pushback is needed.

Whenever a commander's force clashes at a bridge, hill, or walled town, the player can drop directly onto the battlefield in first person inside an embedded WebAssembly port of **UZDoom** — fighting in a custom WAD generated on the spot from that land's geography and unit hit points while casualties feed back into the campaign war every second. Supports 15–30 minute solo, co-op, and PvP rooms, bit-for-bit deterministic replays, and scenarios ranging from procedural maps to historical re-enactments such as *Vienna, 1683*.

<div class="pitch-shots screens">
  <a class="pitch-shot" href="https://gwn.github.io/the-marshal/">
    <img src="img/war-room-battle.webp" alt="Campaign map clash at Lyme Bridge in The War Room" width="1280" height="800" loading="lazy">
    <span>Strategic map &amp; tactical bridge clash</span>
  </a>
  <a class="pitch-shot" href="https://gwn.github.io/the-marshal/#battlefield">
    <img src="img/war-room-doom.webp" alt="First-person battle at Lyme Bridge running on UZDoom inside The War Room" width="1280" height="800" loading="lazy">
    <span>Same clash fought in first person (UZDoom)</span>
  </a>
</div>

*Status: Alpha in development · **[Visit The War Room website ↗](https://gwn.github.io/the-marshal/)***

### 3. Errands: online chores and scheduled tasks

*Errands* handles everyday online tasks across websites and external services on a person's behalf — ordering food or groceries, booking appointments or travel, comparing products, or completing routine forms. It presents a clear plan of what it intends to do and executes writes only after explicit human approval, never ordering, booking, or paying silently.

Paired with server-hosted runs, *Errands* also runs recurring tasks on a schedule while the user is away: conducting market and price research, searching and filtering job openings worth applying to, scanning apartment or home listings against personal criteria, or watching availability and restocks under strict per-run and daily dollar caps — concluding in an interactive report you can ask follow-up questions about. We build *Errands* as an open reference architecture so developers can see how trustworthy agentic workflows fit natively on Vili.

*Status: Reference app in development.*

### 4. The Professional: persistent rooms for clients

Built for independent professionals — language tutors, trainers, coaches, and advisors — *The Professional* adapts to a practitioner's own methodology through data rather than custom code. It combines three connected spaces:

- **A visitor front door** embeddable on the professional's own website to answer prospective clients' questions and capture inquiries.
- **A persistent client room** for each student or client between live sessions, where practice, feedback, and proposed updates to the client's plan wait for the professional's approval.
- **Scheduled check-ins and prep runs** that keep momentum between meetings under predictable cost caps.

Because client rooms and website doors must stay awake when the practitioner's laptop is closed, *The Professional* builds directly on server-hosted rooms — making it the natural first commercial flagship on Vili Cloud, starting with a hands-on pilot among adult language teachers.

*Status: In design (builds on post-0.1.0 server-hosted rooms).*

### 5. Studio: describe an app and build it live

In *Studio*, anyone can describe an application in plain words, try it live beside the conversation as it takes shape, and accept or discard each iteration as a clean diff. Developers can connect Studio directly to a Git repository and work interchangeably between Studio in the browser and their own local editor and coding agent.

Every project created in Studio is a standard, portable Vili app — runnable locally with `vili dev`, compilable to standalone bundles, or hostable with one click on Vili Cloud.

*Status: In development · Dedicated website coming soon.*

---

## Two horizons: Vili 0.1.0 and what follows

To ship a rock-solid foundation without ambiguity, we separated Vili's immediate open-source contract (`0.1.0`) from the server-hosted and cloud extensions that layer on top of it.

| Horizon | Scope & deliverables | Current status |
| --- | --- | --- |
| **1. Vili 0.1.0**<br>*(Open-source core)* | **14 chapters, 676 checkable rules** ([Read the Spec](spec.md)): standalone Node (`dist/app.mjs`) & static web (`dist/web/`) builds over [Libretto](https://libretto-protocol.github.io/libretto/); topics & revision history; multi-actor conversations & programmable flows; model- and code-driven actors; operations, OAuth/key service adapters, approvals & crash-safe write reconciliation; E2EE shared rooms via invitation tokens; spoken turns & read-aloud; unified local profile `providers` with spending caps & `privatePrompts`; deterministic headless testing (`startDrive`). | **Spec complete.** [Libretto](https://libretto-protocol.github.io/libretto/) working draft published. ~118k lines of pre-`0.1.0` TypeScript are being ported and simplified chapter by chapter to the `0.1.0` contract, followed by rule-keyed conformance tests and the Coding Agent Guide. |
| **2. Next Horizons & Vili Cloud**<br>*(Managed & real-time extensions)* | **Always-on server-hosted rooms**, embeddable visitor front doors, and scheduled background runs (*The Professional*, *Errands*); **real-time stepped worlds** and custom visual canvases (*The War Room*); **mobile push reminders & incoming phone-style voice calls** (building on our Android call prototype); and **Vili Cloud** (unified credits, card payments, hosted rooms, encrypted sync, and *Studio*). | Early server, router, credit ledger, and Android call prototypes exist; full rollout follows the `0.1.0` core and conformance pass. |

---

## The road to launch & partnering

We are preparing for a single, focused public launch once the codebase matches the `0.1.0` specification, the Coding Agent Guide is verified, and flagship demos of *The Cabinet* and *The War Room* are ready to try end to end.

**How developers meet Vili:**

1. **Inside their coding agent first** — through a concise Authoring Guide distilled directly from the spec, starter templates (`vili new`), agent skills/plugins, and machine-readable Libretto/MCP bindings.
2. **Private early-builder trial** — five to ten invited developers building real apps from the guide alone to pressure-test ergonomics before public release.
3. **Public open-source release** — opening the Vili repository under Apache-2.0 alongside live playable showcases of [*The War Room*](https://gwn.github.io/the-marshal/) and [*The Cabinet*](https://gwn.github.io/the-cabinet/), short unedited build walkthroughs, GitHub Discussions, and Discord.

### Partnering and early conversations

Vili is currently pre-release and privately developed while we bring the runtime to the `0.1.0` specification. Ahead of launch, we are glad to connect with:

- **Prospective co-builders and technical or product partners** drawn to open-source developer tools, multi-character AI systems, and human-in-the-loop software.
- **Early developers and small studios** building character-driven, collaborative, or agent-operable apps with coding agents who would like to try the early preview and authoring guide.
- **Educators, tutors, and coaches** interested in piloting persistent client rooms with *The Professional*.

Reach out at **[info@vili.pub](mailto:info@vili.pub)**.
