# The Vili spec

Vili apps will blow your mind. Coming soon. Stay tuned.

## What Vili is

**Vili** is an open-source framework for building apps where
people and AI models talk, decide, and work together. A Vili app
defines its data, conversations, and available actions
independently of any visual interface, so the same app can be used
through multiple faces — in a terminal, in a browser, or directly
by another program.

**Core building blocks**

- **Scenes, conversations, approvals, and history out of the
  box.** Vili gives an app a set of distinct building blocks
  designed to work together: interactive scenes, multi-model
  conversations across providers, explicit approvals and
  crash-safe reconciliation for sensitive actions, and structured
  data with built-in revision history.

- **Multiple participants and AI characters.** A conversation can
  involve one person or several, alongside one or more AI
  characters. Each character can be defined by a model (with its
  own persona and voice), by custom code, or by both.

- **Programmable conversation flows.** Plain code defines who
  speaks next and how a conversation progresses. Depending on the
  app, a flow can run a simple one-to-one chat, a group chat, a
  moderated panel, a multi-round debate scored by a judge, a
  writers' room where one character drafts and another critiques
  before a person approves, or a tabletop game led by an AI game
  master.

- **Spoken turns and read-aloud.** Characters can listen and reply
  aloud, and people can listen to replies or take spoken turns
  alongside written messages.

**Multiple faces and low-friction automation**

- **Usable without a browser, low friction for programs, agents,
  and tests.** Every Vili app exposes its scenes semantically
  through an open, UI-agnostic protocol with standard bindings —
  including the Model Context Protocol (MCP) as well as direct
  programmatic bindings for non-AI scripts and services. A Vili
  app always works without a custom web UI, provides the same
  semantics from a terminal or a browser, and lets coding agents,
  external programs, and automated tests inspect state and trigger
  actions directly without screen-scraping or browser automation.

- **Shared rooms via invitation tokens.** A person can share a
  workspace, document, or conversation through a self-contained
  invitation token, and place AI characters alongside human
  guests. Traffic between machines is encrypted end to end over a
  shared room relay.

**Local data, keys, and building**

- **Local profiles, providers, and spending caps.** App data and
  connected service credentials stay on the user's own device — in
  isolated plain-file folders on desktop/Node or in browser
  `IndexedDB` on the web. An app declares the models and external
  service adapters it needs (and may optionally keep its prompts
  private on chosen providers), while the user configures an
  ordered list of providers on their local profile and connects
  external services via API keys or OAuth. For each model or
  speech call, Vili looks up a supporting provider in that list —
  failing with a clear error if none supports the required model —
  under an explicit dollar spending cap that tracks every call's
  cost.

- **Structured for humans and coding agents alike.** An app
  follows a predictable project layout — YAML declarations,
  Markdown prompts, and TypeScript or JavaScript modules of any
  size for scenes, flows, operations, adapters, and supporting
  application code or packages — so both humans and coding agents
  know where every piece lives. One authoring CLI (`vili`)
  scaffolds, tests, develops, and compiles standalone Node and
  static web bundles that run directly in any browser, terminal,
  or MCP/protocol client with no Vili client required, and build
  errors point directly to the offending file and key.

**Examples of what you can build**

- A simple everyday chat companion with a single AI character.

- A private journal with a counsellor running entirely against a
  model server on your own machine.

- A spoken language tutor or interview coach.

- A personal assistant that reads mail and calendars and asks for
  approval before making any change.

- A trading or order-execution desk that prepares external orders
  for approval, prevents duplicate submissions across drops, and
  reconciles uncertain deliveries.

- A five-expert AI review panel debating a plan under a moderator,
  with two colleagues joining via an invitation.

- A collaborative writers' room or tabletop role-playing game with
  an AI editor or game master, human and AI participants, private
  whispers, and side rooms.

- A research or coding workbench where models inspect files and
  external services, request approval before making changes, and
  preserve a full revision history.

- A negotiation trainer evaluated against hundreds of scripted or
  simulated counterparts with zero UI automation overhead.

## How to read this spec

This document specifies the complete public contract of Vili 0.1.0
([`limits.11`](#versions-and-series)). Internal details not stated
here belong to Vili and may change without notice. No other
document is required to implement Vili 0.1.0 or build an app on
it, and any code that disagrees with this specification is wrong.

Normative rules begin at [chapter 1](#1-vocabulary). Every term
defined in [chapter 1](#1-vocabulary) carries that exact meaning
across this specification, the SDK, project files, and Vili's
runtime messages.

## How this spec is written

This specification is written in clear technical English to be
read linearly from top to bottom. Its opening describes what Vili
is in plain words, [chapter 1](#1-vocabulary) defines Vili's
vocabulary in dependency order, and no rule uses a Vili term, file
name, CLI command, or SDK function before it has been defined,
except for adjacent mutual pairs. When an early rule links ahead
to a later chapter for detail, its sentence stands on terms
already defined and places the forward citation in parentheses.

Each rule states one atomic, checkable requirement in a single
grammatical sentence, numbered within its chapter and cited as
[`vocabulary.43`](#conversations), without telegraphic omissions
or multi-rule semicolon chains. Lines are wrapped to 66 columns
(`pnpm markdown`), and `pnpm spec check` verifies numbering,
cross-references, clickable chapter and rule links, the generated
tables in [chapter 14](#14-limits-refusals-and-versions), and
formatting.

## 1. Vocabulary

Core terms of Vili 0.1.0, defined in dependency order so each term
has one meaning throughout the specification. Its rules are cited
as `vocabulary.N`.

### Roles

1. An **author** is a person or program that writes an app on
   Vili.

2. A **driver** is whoever or whatever interacts with a running
   app: a human, an AI model, a script, an automated test, or a
   combination of these.

### Apps and profiles

3. **Vili** is the framework an app is built on, comprising the
   runtime, the SDK, the `vili` authoring CLI, and the built-in
   `vili serve` provider server.

4. An **app** is a project authored on Vili that compiles into a
   standalone build a driver can open directly.

5. A **profile** is a named, isolated local workspace on a
   driver's device — stored on disk in Node or in `IndexedDB` in a
   browser — that holds its own settings, credentials, dollar
   spending cap, and app data
   ([`data.3`](#profiles-and-device-local-storage)).

6. A **database** is the isolated store of persistent data that a
   profile keeps for one app
   ([`data.1`](#profiles-and-device-local-storage)).

7. A **provider** is a capability-bearing server endpoint
   configured in a profile's ordered routing list — from a
   built-in preset, a custom URL, or Vili's local `vili serve`
   server — that authenticates via API key or OAuth when required
   and delivers chat, private-prompt filling, speech, or
   shared-room capabilities
   ([`actors.24`](#routing-through-ordered-profile-providers)).

8. A **drive** is one active session of a driver using an app on a
   single profile, from opening until close
   ([`data.3`](#profiles-and-device-local-storage)).

9. **Libretto** is the open, UI-agnostic protocol through which
   every drive reads an app's scenes and invokes its actions
   ([`command.30`](#libretto-protocol-behavior)).

10. A **build** is the standalone compiled output Vili writes to
    `dist/` — a self-executing Node bundle (`dist/app.mjs`), a
    static web bundle (`dist/web/`) when portable, and
    `dist/prompts.json` when prompts are private — running
    directly without the `vili` CLI
    ([`command.9`](#vili-new-and-vili-build)).

11. A **build id** is the deterministic hash Vili computes from a
    build's canonical inputs and Vili's version, used to verify
    that drives in a shared topic run the exact same build
    ([`command.12`](#vili-new-and-vili-build)).

More in [chapter 2](#2-an-apps-project),
[chapter 12](#12-profiles-and-data) and
[chapter 13](#13-the-command-and-drives).

### Topics

12. A **topic** is the fundamental unit of an app's state, holding
    structured fields and serving as the unit people share.

13. A **field** is a named, JSON-Schema-validated value on a
    topic, either shared across the topic or stored privately in
    one profile's database.

14. A **revision** is a recorded snapshot in the change history of
    a topic's persistent fields.

15. The **root topic** is the permanent top-level topic created
    automatically when an app first opens on a database, under
    which all other topics live.

16. A **topic kind** is the static declaration of a class of
    topics, specifying its fields, revision policy, and permitted
    capabilities.

More in [chapter 4](#4-topics-and-fields).

### Actors and models

17. A **prompt** is a named text template for a model call
    together with the generation settings attached to it.

18. A **variant** is a named model tier tested by the author (such
    as `best`, `economy`, or `private`) that a driver can select
    for a database.

19. An **actor** is an AI character in an app, defined by a model
    and persona, by custom `play` code, or by both
    ([`actors.4`](#actor-files-and-definition-modes)).

20. A **persona** is the prompt that defines who an actor is when
    a model speaks for it.

More in [chapter 6](#6-actors-and-models).

### Collections

21. A **collection** is a named catalogue of typed entries shipped
    with an app (including the built-in `actors` collection),
    which drivers may optionally extend, copy, or disable.

22. An **entry** is one item in a collection, holding a title,
    typed fields, and any prompts declared by that collection.

More in [chapter 4](#4-topics-and-fields) and
[chapter 6](#6-actors-and-models).

### Scenes

23. A **scene** is an addressable view of an app that a driver
    reads and interacts with.

24. A **route** is the URL-like path pattern that addresses a
    scene within an app.

25. A **container** is the synchronous function that computes a
    scene's current tree from its route and query parameters.

26. A scene's **tree** is the plain object returned by its
    container, whose entries (**parts**) represent the values,
    controls, links, conversations, and actions exposed over
    Libretto.

27. A **hook** is a reactive `use*` function called inside a
    container to read state tracked by Vili
    ([`sdk.4`](#viliaivili-hooks)).

28. An **action** is a callable operation exposed in a scene's
    tree with a typed input schema and execution handler.

29. A **live control** is an interactive value part in a scene's
    tree with its own `set` handler, serialized as a Libretto
    `field` ([`scenes.47`](#actions-and-live-controls)).

30. A **press** is one invocation of an action in a scene's tree
    by a drive.

31. A drive **acts** when it executes a press on an action.

32. The **layout** is an optional shared container whose returned
    parts are appended to every normal scene's tree
    ([`scenes.66`](#navigation-middleware-and-layout)).

33. The **error scene** is the fallback scene rendered in place of
    a requested address whenever navigation or rendering fails
    ([`scenes.68`](#the-error-scene)).

More in [chapter 8](#8-scenes).

### Together

34. **Together** is Vili's multi-participant subsystem by which
    multiple drivers share a topic across separate profiles.

35. A **seat** is a named slot in a topic for one participant.

36. The **owner** of a topic is the driver whose profile created
    the topic, hosts its execution, and pays for its model and
    speech calls.

37. An **invitation** is a self-contained token granting entry to
    one or more open seats of a shared topic.

38. The **invitation scene** is the scene presented when a drive
    opens with an untaken invitation token
    ([`together.26`](#joining-and-leaving)).

39. A **member** is a driver occupying a seat in a topic: the
    owner on their profile, a human guest on the profile where
    they accepted an invitation, or a seated actor on an isolated
    profile created by Vili.

40. A **guest** is any non-owner member of a topic, whether a
    human who joined via an invitation or an actor placed in a
    seat ([`together.63`](#seated-actors)).

41. A topic's **host** is the owner's running process that holds
    the topic's authoritative state and executes its code.

42. A **room** is an end-to-end encrypted WebSocket relay channel
    at a provider's `/rooms` endpoint where a shared topic's host
    and guests exchange sealed frames
    ([`together.83`](#provider-room-relay-and-presence)).

More in [chapter 10](#10-together).

### Conversations

43. A **conversation** is an ordered exchange of messages within a
    topic, stored persistently in the database or transiently in
    memory.

44. A **conversation kind** is the static declaration of a
    conversation's fields, execution limits, voice options, and
    prompts.

45. A **flow** is the code that orchestrates a conversation: each
    step runs to completion and returns what the conversation
    waits for next.

46. An **ask** is a turn requested by a flow from either a model
    or a set of conversation members.

47. A **signal** is a JSON payload sent from one conversation to
    another without appearing as a member-visible message.

48. A **lobby** is Vili's built-in free-form chat conversation
    among the members of a shared topic
    ([`together.59`](#the-lobby)).

More in [chapter 5](#5-conversations-and-flows) and
[chapter 10](#10-together).

### Voice

49. **Voice mode** is a live bidirectional audio session on a
    conversation in which spoken turns become member messages and
    model replies are spoken aloud
    ([`voice.12`](#local-host-conversation-voice-mode)).

50. A **read aloud** is one-way speech playback of text or
    conversation replies on the drive's host while voice mode is
    off
    ([`voice.31`](#spoken-message-text-spoken-narration-and-read-aloud),
    [`voice.32`](#spoken-message-text-spoken-narration-and-read-aloud)).

More in [chapter 11](#11-voice).

### Operations and adapters

51. An **operation** is a named, schema-validated action that
    modifies a topic's fields or interacts with an external
    service, optionally gated by member approval.

52. An **operation group** is a subfolder under `src/ops/`
    grouping related operations under `<group>.<name>`.

53. An **adapter** is a named declaration of an external HTTP
    service (`src/adapters/<name>.yaml`) specifying its allowed
    origins and driver authentication, through which operations
    perform origin-locked reads and audited, crash-safe writes
    ([`ops.9`](#adapters-and-external-service-authentication)).

54. An **approval** is a topic-owned record requesting one or more
    members to authorize a batch of operation calls (**parts**),
    tracking each member's decision and each part's execution
    outcome.

55. A **tool** is a capability offered to a model during an ask,
    backed either by a topic operation or by a documented flow
    function.

56. **Permissions** are standing approvals saved in a profile's
    database when a driver chooses not to be asked again for an
    operation ([`ops.74`](#standing-permissions-always)).

More in [chapter 7](#7-operations-adapters-and-approvals).

### Refusals and versions

57. A **refusal** is Vili rejecting an invalid or disallowed
    operation without mutating state, returning an English
    explanation and, at runtime, an error code
    ([`limits.1`](#refusals), [`limits.5`](#runtime-error-codes)).

58. A **series** is a compatibility line of Vili versions (such as
    `0.1`) within which the public contract relied on by apps does
    not break ([`limits.12`](#versions-and-series)).

More in [chapter 14](#14-limits-refusals-and-versions).

## 2. An app's project

The files an author writes and `vili build` reads, following a
fixed directory layout where every declaration has one location
and file name. Its rules are cited as `project.N`.

### The root

1. A project's root directory contains `app.yaml`, `package.json`,
   and `src/`, and may optionally contain `settings.yaml`.

2. The build reads `app.yaml`, `settings.yaml`, and `src/`,
   ignoring all other files at the project root.

3. Any other files or folders at the project root belong to the
   author and are excluded from the build output.

4. The build generates `.vili.types.ts` beside `app.yaml`, keeps
   compilation caches and dev logs under `.vili/`, and writes
   standalone build outputs into `dist/`
   ([`command.9`](#vili-new-and-vili-build)), none of which is
   edited by hand.

### `src/`

5. Each declaration lives in a fixed folder under `src/`, named
   after its id or declaration name:

| Declaration | Folder | Files |
| --- | --- | --- |
| scene | `src/scenes/` | `<id>.yaml` (declaration) and `<id>.ts` (container, [`scenes.1`](#scene-files)) |
| topic kind | `src/topics/` (nested inside its parent kind's folder) | `<kind>/topic.yaml`, or `src/topics/topic.yaml` for the root topic |
| conversation kind | its topic kind's folder | `<name>.conversation.md` (declaration) and `<name>.flow.ts` (flow) |
| field mask | its topic kind's folder | `mask.ts`, required when any field of the kind uses `shared: masked` ([`together.42`](#guest-readwrite-access-and-maskts)) |
| actor | `src/actors/` (the `actors` collection, [`topics.68`](#collections-1)) | `<id>.md`, optional `<id>.code.ts` ([`together.75`](#seated-actors-with-custom-play-code)), and optional `collection.yaml` |
| collection | `src/collections/<name>/` | `collection.yaml` and one `<id>.md` file per shipped entry |
| operation | `src/ops/` or `src/ops/<group>/` | `<name>.yaml` (declaration) and `<name>.ts` (implementation) |
| adapter | `src/adapters/` | `<name>.yaml` (declaration, [`ops.9`](#adapters-and-external-service-authentication)) |

6. An app may include at most one `src/middleware.ts` and at most
   one `src/layout.ts`
   ([`scenes.64`](#navigation-middleware-and-layout),
   [`scenes.66`](#navigation-middleware-and-layout)), and
   providing two files for either is refused, naming both files.

7. Any code module in `src/` may be written in JavaScript (`.js`)
   instead of TypeScript (`.ts`), and providing both `.ts` and
   `.js` for the same module is refused, naming both files.

8. Placing any `.tsx` or `.jsx` file inside `src/` is refused by
   the build, naming the file.

9. Every declaration id or name begins with a lower-case ASCII
   letter followed by at most 60 lower-case ASCII letters, digits,
   `_`, or `-`.

10. Any other `.ts` or `.js` file under `src/` is supporting
    application code that modules may import via relative paths.

11. Inside a topic kind's folder, each subfolder declares a child
    topic kind and each file belongs to the topic kind itself.

### Build refusals on project structure

12. A symbolic link at any declaration path is refused by the
    build, naming the link.

13. Any file or folder under `src/` that resolves outside `src/`
    through a symbolic link is refused, naming it.

14. A declaration containing an unrecognized key is refused by the
    build, naming the file and the key.

15. A declaration schema containing an unsupported JSON Schema
    keyword is refused by the build, naming the file and the
    keyword.

16. Any unrecognized file inside `src/topics/` or a child topic
    kind's folder ([`project.5`](#src)) is refused by the build,
    naming the file.

### Code size and packages

17. An app's own source code in a build may total at most 100 MiB,
    excluding installed npm packages and Vili's runtime.

18. Application modules may import any package declared in
    `package.json` and installed in the project, with no allowlist
    imposed by Vili.

### Spans of time

19. A **span of time** in a declaration or SDK call is a string
    combining a positive number and a unit among `s`, `m`, `h`,
    `d`, or `w` (seconds, minutes, hours, days, or weeks), such as
    `'60s'`, `'5m'`, or `'24h'`.

### Prompt files

20. Actor files ([`actors.1`](#actor-files-and-definition-modes)),
    collection entry files ([`topics.63`](#collections-1)), and
    conversation kind files
    ([`conversations.3`](#conversation-kind-files)) all use the
    **prompt file** format: a YAML front-matter block enclosed
    between `---` lines, followed by zero or more prompt blocks.

21. Each prompt block begins with `prompt: <name>`, followed
    immediately by optional `key: value` setting lines, one blank
    line, and the raw prompt text up to the next prompt separator
    or end of file.

22. A prompt block accepts at most three settings — `effort`
    (`low`, `medium`, `high`, `xhigh`, or `max`), `thinking`
    (`auto` or `off`), and `maxTokens` (1 to 131072) — each given
    at most once as a single value or a per-variant map
    ([`actors.7`](#models-and-generation-settings)), and any other
    setting line is refused, naming the file and line.

23. Subsequent prompt blocks are separated by a `---` line whose
    next non-empty line begins with `prompt:`, while any other
    `---` line is kept literally as part of the prompt text.

24. Only blank lines may appear between the closing `---` of the
    YAML front matter and the first `prompt:` line, and any stray
    text there is refused, naming the file.

25. A prompt's name follows the identifier format of
    [`project.9`](#src) (at most 60 trailing characters), and two
    prompts with the same name in one file are refused, naming the
    file and the duplicate name.

26. Every prompt's body text must be non-empty and at most 256
    KiB.

## 3. The app file

`app.yaml` declares the app's identity, model variants, optional
private-prompt providers, and optional fallback scenes. Its rules
are cited as `appfile.N`.

### Keys

1. `app.yaml` accepts only the keys in this table, and any other
   key is refused by the build, naming it:

| Key | Value | Required |
| --- | --- | --- |
| `id` | the app's identifier in profiles, directories, and CLI commands ([`project.9`](#src)) | yes |
| `name` | human-readable display name, 1 to 60 characters | yes |
| `summary` | short description of the app, 1 to 400 characters | yes |
| `icon` | an emoji or short symbol, 1 to 16 characters | yes |
| `language` | BCP 47 language tag the app is authored in, defaulting to `en` | no |
| `modelVariants` | 1 to 3 of `best`, `economy`, and `private`, with `best` listed first ([chapter 6](#6-actors-and-models)) | no |
| `privatePrompts` | base `http://` or `https://` provider URL (no path, query, or fragment) or a list of 1 to 10 such URLs hosting `dist/prompts.json` ([`actors.32`](#private-prompts)) | no |
| `errorScene` | scene id rendered on navigation or container errors ([`scenes.68`](#the-error-scene)); when omitted, Vili uses its built-in error scene ([`scenes.69`](#the-error-scene)) | no |
| `invitationScene` | scene id rendered when claiming an invitation token ([`together.26`](#joining-and-leaving)); when omitted, Vili uses its built-in invitation scene ([`together.27`](#joining-and-leaving)) | no |

2. The build refuses `errorScene` or `invitationScene` if either
   names a nonexistent scene, names `home`, or names the same
   scene as the other, citing the offending key.

### Prompts in the build

3. An app's prompts consist of its actors' personas, its
   conversation kinds' prompts, and its collection entries'
   prompts.

4. When `privatePrompts` is omitted, all prompt texts are bundled
   inside `dist/app.mjs` and `dist/web/`; when `privatePrompts` is
   set, prompt texts are stripped from both bundles and written
   solely to `dist/prompts.json` ([`actors.32`](#private-prompts),
   [`command.9`](#vili-new-and-vili-build)).

5. Flows reference prompts through prompt handles
   ([`conversations.7`](#conversation-prompts),
   [`topics.77`](#collections-1)), and passing a raw string
   literal to `instructions` on an ask is refused by the build,
   naming the file and line.

## 4. Topics and fields

How an app models state: the hierarchy of topics, `topic.yaml`
declarations, field visibility and validation, optimistic
concurrency, revision history, parent-to-child capabilities, and
collections. Its rules are cited as `topics.N`.

### The topic hierarchy

1. An app's topics form a tree rooted at the single root topic.

2. Every topic kind except `root` has exactly one parent kind and
   lives as a subfolder inside that parent kind's folder
   ([`project.5`](#src), [`project.11`](#src)).

3. Vili creates the root topic automatically when an app first
   opens on a database, and the root topic can never be recreated
   or deleted.

4. The root topic's kind is always named `root`, and no child
   topic kind may use that name.

5. Every topic has an immutable string id, either supplied by the
   app at creation time or generated by Vili.

### Topic kind declaration

6. `topic.yaml` accepts only the keys in this table, and any
   unknown key is refused by the build, naming it:

| Key | Value | Chapter |
| --- | --- | --- |
| `title` | human-readable title of the kind | |
| `noun` | singular noun Vili uses when referring to a topic of this kind in messages | |
| `nouns` | plural noun, defaulting to `noun` with `-s` or `-es` | |
| `params` | JSON Schema validating the immutable creation parameters of the topic | |
| `fields` | map of field names to JSON Schemas | |
| `initial` | map of initial values for required fields | |
| `approval` | default approval requirement for writes to shared fields of this kind | 7 |
| `history` | `false` disables revision tracking; defaults to `true` | |
| `scene` | scene id in which a topic of this kind is opened | 8 |
| `ops` | list of operation names (`<name>` or `<group>.<name>`) usable in this kind | 7 |
| `childKinds` | fields and operations handed down to specific child kinds ([`topics.56`](#parent-capabilities-handed-to-a-child-childkinds)) | |
| `sharing` | multi-participant Together configuration for this kind | 10 |

7. Runtime refusal and status messages never use the word "topic",
   substituting the topic kind's `noun` instead.

8. A topic's creation parameters are validated against `params`
   when created, are visible identically to all members, and are
   read-only thereafter.

### Fields

9. Every field is declared under `fields` with a JSON Schema, and
   every write to that field is validated against its schema.

10. A field is required unless its schema specifies
    `optional: true`, and every required field must have a
    starting value under `initial`.

11. If a later build adds a new field to an existing topic kind,
    existing topics read that field at its `initial` value (or as
    unset when optional).

12. A field's `shared` attribute controls visibility: `true` (the
    default) stores one shared value visible to every member,
    `masked` filters that shared value per member through the
    kind's `mask.ts`
    ([`together.43`](#guest-readwrite-access-and-maskts)), and
    `false` stores an independent private value in each member's
    own database.

13. A masked field handed down to a child topic via `childKinds`
    ([`topics.58`](#parent-capabilities-handed-to-a-child-childkinds))
    remains masked through the parent kind's `mask.ts` when read
    in scenes.

14. Flows and operation `run` handlers always read the unmasked
    value of a `shared: masked` field.

15. Neither a flow nor an operation's `run` can read a member's
    private (`shared: false`) field.

16. A field declared with `keep: false` lives in process memory
    only, is excluded from revisions, and cannot be accessed by
    the flow of a persistent (`keep: true`) conversation.

17. A shared field inherits its topic kind's `approval` policy
    unless the field declares its own `approval`.

18. A shared field's `approval` may be `owner`, `all-members`, or
    omitted (no approval), while specifying `self` on a shared
    field is refused by the build, naming the field.

19. A private (`shared: false`) field cannot declare `approval`
    (refused by the build, naming the field): writes from that
    member's own scene run without approval, whereas writes
    targeting that member from elsewhere ask that member.

### Reaching a topic

20. Calling `useTopic('root')` in a container returns the handle
    to the root topic and takes no id argument.

21. For any child kind, `useTopic(kind, id)` returns the handle to
    that topic, and passing an id belonging to a different kind is
    refused, naming both kinds.

22. A flow receives its conversation's topic handle as `topic` on
    its context argument
    ([`conversations.16`](#flow-functions-and-strands)), and an
    operation's `run` receives its topic handle as `ctx.topic`
    ([`ops.33`](#run-and-check)).

23. A flow or operation `run` can access its own topic, any
    descendant topic below it, and the parent members explicitly
    exposed via `childKinds`
    ([`topics.56`](#parent-capabilities-handed-to-a-child-childkinds)),
    and no other topic.

### Reading and updating fields

24. In a container, `topic.fields` holds the current values of
    shared fields and this member's private fields, and reading an
    individual field subscribes the scene only to changes on that
    field.

25. In a flow or operation `run`, `await topic.current()` returns
    a snapshot of the topic's current fields.

26. Calling `topic.update({ name: value })` writes the given field
    values.

27. When `topic.update({ name: value })` or `topic.ops.set` runs
    inside a scene press
    ([`ops.38`](#approval-policies-and-implied-consent)), Vili
    refuses the entire write with `app_conflict` (naming the
    field) if another drive modified any target field after the
    pressing scene last read that field.

28. A target field that the pressing scene never read is exempt
    from [`topics.27`](#reading-and-updating-fields) and is
    written as given.

29. Calling `topic.update(fields => { … })` mutates a draft copy
    of the fields and commits only the keys changed, retrying the
    callback on fresh fields if a concurrent write modified any
    targeted field.

30. A functional `topic.update` retries at most 5 times before
    aborting without writing and refusing with `app_conflict`.

31. If an update callback throws an error, no fields are written
    and `topic.update` rethrows that error.

32. Passing `{ expected }` to `topic.update(change, { expected })`
    refuses immediately with `app_conflict` (naming the field)
    without retrying if any target field changed after shared
    revision `expected`.

33. Writing `null` to an optional field — or deleting its key
    inside an update callback — clears the field so it reads as
    unset.

34. Updating an object-valued field writes only the top-level keys
    whose values changed, allowing concurrent updates to disjoint
    keys of the same field to succeed together.

35. Attempting to write a field name not declared by the topic
    kind is refused with `app_invalid`, naming the field.

### Revisions

36. Every committed write to one or more persistent shared fields
    records a new shared revision, unless the topic kind sets
    `history: false`.

37. Persistent private (`shared: false`) fields record their own
    revision entries in that member's database, each tagged with
    the shared revision number current at the time of the write.

38. `topic.revision` holds the latest shared revision number,
    starting at `0` when the topic is created.

39. `topic.history` lists the topic's shared revisions interleaved
    chronologically with this member's own private revisions.

40. Calling `topic.read(revision)` returns a read-only snapshot of
    the shared fields at that shared revision paired with this
    member's private fields at that point.

41. Calling `topic.checkpoint({ title })` records a named shared
    revision without changing any field, and is refused if the
    kind has `history: false` or has no persistent shared fields.

### The built-in `set` operation

42. Every field write executes through Vili's built-in `set`
    operation: `topic.ops.set({ at, value })` writes `value` to
    `at`, where `at` is either a field name or a JSON Pointer
    rooted at a field.

43. `topic.update` translates into one simultaneous `set` call per
    modified field.

44. If any modified field in a `topic.update` call requires
    approval, the entire update is held together as a single
    multi-part approval ([`ops.55`](#multi-part-approvals)), and
    mixing fields that require approval from different sets of
    members is refused with `app_refused`, naming the fields.

### Child topics

45. Child topics of a given kind are accessed via
    `topic.topics.<kind>`, which provides `list`, `create`,
    `open`, and `delete` scoped strictly to direct children of
    `topic`.

46. Only the topic's owner may create or delete child topics;
    calls from a guest's scene or from a flow running on a guest's
    turn are refused with `app_refused`.

47. `list({ fields })` returns all child topics of that kind along
    with the requested shared field names (at most 64 fields,
    never private fields).

48. `create({ params })` validates `params`, creates a new child
    topic initialized from `initial`, and returns its handle.

49. `create({ params, id })` assigns that explicit id to the child
    topic and refuses with `app_conflict` if a topic with that id
    already exists.

50. Calling `topic.delete()` deletes the topic and recursively
    deletes every descendant topic beneath it.

51. Deleting a topic while any conversation in it or its
    descendants is actively answering is refused with
    `topic_busy`.

52. Any subsequent operation on a handle to a deleted topic is
    refused with `topic_deleted` and the sentence
    `"This <noun> was deleted."`

### Unified topic handles across scenes, flows, and operations

53. A topic handle exposes the same members, argument shapes, and
    return values across scenes, flows, and operations, except for
    the reactive-versus-async distinction in
    [`topics.54`](#unified-topic-handles-across-scenes-flows-and-operations)
    and the context-specific methods in
    [`topics.55`](#unified-topic-handles-across-scenes-flows-and-operations).

54. Properties that are reactive values on a scene's topic handle
    are exposed as async snapshot methods on a flow's or
    operation's topic handle.

55. Driver-initiated actions (such as `leave`) exist only on a
    scene's topic handle, whereas `topic.wake`
    ([`together.71`](#seated-actors)) exists only in flows and
    operations.

### Parent capabilities handed to a child (`childKinds`)

56. In `topic.yaml`, `childKinds.<child>` may specify `gives` (a
    list of at most 32 shared fields of the parent) and `ops` (a
    list of operations declared on the parent), refusing any other
    key by name.

57. Listing a private (`shared: false`) field in `gives` is
    refused by the build, naming the field.

58. In a child topic's scene, `topic.parent.fields` reactively
    exposes the fields listed in `gives`, while in a flow or
    operation `await topic.parent.current()` returns their current
    snapshot.

59. Each operation listed in `childKinds.<child>.ops` is callable
    on the child as `topic.parent.ops.<name>` across scenes,
    flows, operations, and model ask `tools`.

60. Invoking `topic.parent.ops.<name>` executes the operation
    against the parent topic under the parent's approval rules,
    passing the calling child's `{ kind, id }` as `ctx.child`.

61. Parent fields and operations handed down via `childKinds` are
    accessible in the owner's scenes, flows, and operations, while
    `topic.parent` reads empty in a guest's scenes.

62. A child topic cannot access anything else on its parent
    ([`topics.23`](#reaching-a-topic)), and `root` has no
    `parent`.

### Collections

63. Each custom collection lives in `src/collections/<name>/`
    ([`project.5`](#src)), containing `collection.yaml` and one
    prompt file `<id>.md` ([`project.20`](#prompt-files)) per
    shipped entry.

64. `collection.yaml` accepts only the keys in this table, and any
    unknown key is refused by the build, naming it:

| Key | Value | Default when omitted |
| --- | --- | --- |
| `title` | human-readable collection title | required (refused if absent) |
| `fields` | map of entry field names to JSON Schemas (or `schema` for a single object schema, never both) | entries have no custom fields |
| `references` | map from a field name to another collection whose entry id that field holds | none |
| `groups` | list of 1 to 32 group names partitioning entries | ungrouped |
| `prompts` | list of 1 to 32 allowed prompt names on entries ([`topics.80`](#collections-1)) | entries carry no prompts |
| `slots` | map of template slot names to `string`, `number`, `integer`, `boolean`, or `{ type, default, description }` | prompts accept no slots |
| `canAdd` | `true` or `{ defaultEntry }`, allowing drivers to add custom entries and copy shipped ones | `false` |
| `canDisable` | `true`, allowing drivers to disable and re-enable entries | `false` |
| `whenDisabled` | explanation (at most 300 characters) of what disabling an entry affects; valid only with `canDisable` | none |

65. When a collection defines `groups`, each of `slots`, `canAdd`,
    and `canDisable` may be given as a map keyed by group name,
    defaulting to none/`false` for omitted groups.

66. An entry's YAML front matter requires `title`, requires
    `group` when the collection defines `groups`, and validates
    all remaining keys against the collection's entry fields.

67. Inside an entry prompt or conversation prompt, `{{name}}`
    marks a template slot (`name` matching a lower-case letter
    followed by at most 40 lower-case letters, digits, or `_`,
    with `\{{` escaping literal braces), and using an undeclared
    slot in an entry prompt is refused, naming it.

68. The app's actors form a built-in collection named `actors`
    (which no folder under `src/collections/` may use), optionally
    configured by `src/actors/collection.yaml` without `prompts`
    or `slots` because an actor's sole prompt is its slot-free
    `persona` ([`actors.3`](#actor-files-and-definition-modes)).

69. When `src/actors/collection.yaml` is absent, actors are
    ungrouped, cannot be added or disabled by drivers, and are all
    enabled.

70. Shipped collection entries remain immutable; driver-added
    entries, copies, and disabled flags are stored per profile
    inside the app's database
    ([`data.12`](#database-contents-and-size-limits)).

71. Calling `useCollection(name, { group })` (for a collection
    name or `'actors'`) returns `items`, `enabled`, `get(id)`,
    `among(ids)` (preserving the given id order), `revision`,
    `declaration` (title, groups, slots, permissions, and
    `whenDisabled`), and the mutation methods of
    [`topics.73`](#collections-1).

72. In a scene, each read entry exposes `id`, `title`, `fields`,
    `group`, `source` (`'shipped'` or `'own'`), and `enabled`,
    never exposing prompt text.

73. A collection handle provides `add(entry)`,
    `copy(source, { id, title })`, `update(id, change)`,
    `remove(id)`, and `switchOff(id, off)`, refusing with
    `app_refused` whenever the collection disallows that mutation
    or when `update` or `remove` targets a `'shipped'` entry.

74. `add` accepts `{ id, title, group, prompts, fields }` (plus
    `model` and `voice` for `actors`,
    [`actors.6`](#models-and-generation-settings),
    [`voice.10`](#actor-voices)), where each entry in `prompts`
    maps a declared prompt name to
    `{ text, effort, thinking, maxTokens }` with `text` at most
    256 KiB, while `update` patches selected keys and deletes a
    prompt when mapped to `null`.

75. Each of the five collection mutation methods accepts an
    optional `{ expectedRevision }` and refuses with
    `app_conflict` if the collection's revision moved past it.

76. In a flow or operation `run`, `app.collections.<name>` exposes
    the entries currently enabled in the owner's database, keyed
    by entry id and iterating in collection order.

77. Each entry in `app.collections.<name>` includes the
    scene-visible entry properties ([`topics.72`](#collections-1))
    plus `entry.prompts.<name>` (an opaque prompt handle that
    refuses unknown prompt names by naming the collection, entry,
    and prompt) and `entry.prompts.<name>.with(values)` to fill
    template slots.

78. Passing an entry prompt handle in an ask's `instructions`
    ([`conversations.44`](#asking-a-model)) includes that prompt's
    text in the model request without exposing the raw text to
    application code.

79. In a shared topic, a guest's scenes read collections using the
    entries enabled in the owner's database.

80. An entry file may define only prompt names listed in its
    collection's `prompts` key (and no prompts when `prompts` is
    omitted), refusing any other prompt name by file and name.

## 5. Conversations and flows

Conversation declarations, replay-safe flow steps, waits, model
asks, tool loops and held approvals, context compaction, lifecycle
closing, and message ordering. Its rules are cited as
`conversations.N`.

### Conversation kind files

1. A conversation kind consists of two files in its topic kind's
   folder — `<name>.conversation.md` and `<name>.flow.ts` — and
   omitting either file is refused by the build, naming the
   missing file.

2. The build refuses a conversation kind named `lobby` on a topic
   kind with `sharing`, and refuses `thinking` on a topic kind
   that seats actors ([`together.2`](#shared-topics-and-seats)),
   as both names are reserved by Vili.

3. `<name>.conversation.md` is a prompt file
   ([`project.20`](#prompt-files)) whose YAML front matter
   configures the conversation kind and whose prompt blocks define
   the kind's named prompts.

4. The front matter of `<name>.conversation.md` accepts only these
   keys, refusing any other key with `app_invalid` by name:

| Key | Value | Required | Chapter |
| --- | --- | --- | --- |
| `title` | human-readable title of the conversation kind, 1 to 120 characters | yes | |
| `keep` | `true` persists conversations in the database; `false` holds them in memory only until the app closes | yes | |
| `fields` | map of conversation-scoped field names to JSON Schemas | no | |
| `initial` | initial values for required conversation fields | no | |
| `purpose` | single sentence (at most 500 characters) supplied to the first model ask when neither `message` nor `data` is given | no | |
| `compaction` | automatic history summarization policy ([`conversations.60`](#compaction) to [`conversations.65`](#compaction)) | no | |
| `limits` | per-ask model, tool, byte, and silent-ask bounds ([`conversations.46`](#asking-a-model) to [`conversations.48`](#asking-a-model), [`conversations.58`](#asking-a-model)) | no | |
| `voice` | spoken-turn and narration configuration ([`voice.11`](#local-host-conversation-voice-mode)) | no | 11 |

5. A conversation field may never be named `messages` or
   `approvals`, and the build refuses either name.

### Conversation prompts

6. When a model call combines an actor's persona with one or more
   ask prompts, each generation setting (`effort`, `thinking`,
   `maxTokens`) resolves to the highest value specified among
   them.

7. Inside a flow, `conversation.prompts.<name>` returns an opaque
   handle to that prompt from `<name>.conversation.md`, refusing
   unknown prompt names by file and name.

8. Calling `conversation.prompts.<name>.with(values)` returns a
   prompt handle with its template slots
   ([`topics.67`](#collections-1)) filled as plain text from
   `values`.

### Starting and looking up conversations

9. Conversations of kind `<name>` on a topic are accessed via
   `topic.conversations.<name>`, which exposes `start`, `open`,
   and `list` identically in scenes, flows, and operations.

10. Calling `start()` creates a new conversation with a generated
    id and returns its handle, while `start({ id })` assigns an
    explicit id (a lower-case letter or digit followed by at most
    60 lower-case letters, digits, `_`, or `-`).

11. Calling `start({ id })` when a conversation with that id has
    already started returns the existing conversation without
    starting a new one.

12. A conversation may be started from the owner's scene or from
    any flow or operation `run`, whereas calling `start` from a
    guest's scene is refused with `app_refused`.

13. `open(id)` returns a handle for that conversation id, and
    `list()` returns all started conversations of that kind on the
    topic that the caller is permitted to read.

14. Every mutating call on a conversation id that has not been
    started is refused with `not_found`.

### Flow functions and strands

15. `<name>.flow.ts` exports only functions: a default export
    invoked when the conversation starts, top-level continuation
    functions referenced by waits, and an optional `onClose` hook.

16. Every flow function receives a single context object
    containing `app`, `topic`, `conversation`, `settings`, `at`,
    `got`, and `carried`.

17. `at` is the ISO 8601 timestamp recorded when the step first
    began, remaining identical if the step replays after a crash.

18. `settings` holds a snapshot of the topic owner's app and
    general settings on every step.

19. `got` holds the value produced by the wait that woke the
    continuation, and is `undefined` on the initial default-export
    call.

20. Each flow function runs to completion and returns a single
    wait, an array of waits, a named map of waits, `close()`, or
    nothing.

21. Returning an array of waits starts a race in which the first
    wait to settle wakes its continuation and cancels the rest.

22. Returning a plain object of named waits forks one concurrent
    **strand** per key (up to at most 16 active strands per
    conversation, each key matching
    `[A-Za-z_$][A-Za-z0-9_$]{0,63}`).

23. Returning nothing ends the current strand while at least one
    other strand remains waiting, and is refused with
    `app_invalid` if no other strand is active.

24. A wait's `next` option must reference a top-level exported
    function of the same flow file (defaulting to the default
    export when omitted), refusing inline closures, nested
    functions, or string names.

25. Passing `fn.with(data)` as `next` attaches JSON state `data`
    (at most 64 KiB) that arrives as `carried` when `fn` wakes.

26. Flow waits must be returned rather than awaited, and awaiting
    or inspecting a wait value is refused with guidance on
    returning it.

27. If a host process stops mid-step, Vili replays the interrupted
    flow function from its start on recovery and deduplicates
    already-recorded messages, model asks with matching inputs,
    field updates, child topic creations, and adapter writes
    ([`ops.24`](#adapter-reads-writes-and-reconciliation)).

28. An uncaught exception inside a flow function halts the
    conversation in an error state until the owner calls
    `conversation.retry()`
    ([`conversations.78`](#conversation-handle-inside-a-scene)).

### Waits

29. Returning `conversation.ask(members, { next })` opens the
    floor for those members to reply and delivers their collected
    replies as `got`; opening a second member ask while one is
    already open is refused with `app_refused`.

30. Outside a lobby ([`together.60`](#the-lobby)), sending a
    member message when no open member ask includes that member is
    refused with `conversation_no_turn` and the sentence
    `"No one is asked to speak right now."`

31. A member ask accepts `serial` (`false` for parallel replies,
    `true` for strict list order, or `{ rotate: true }` to shift
    the starting speaker each round), `rounds` (1 to 1,000,
    defaulting to 3), `messages` (maximum total replies), `quorum`
    (`'all'`, a count, or `{ count, ifBelow: 'wait' | 'end' }`),
    `skipPolicy`, and `to` (restricting reply audience,
    [`together.50`](#audience-restricted-messages-and-sub-conversations)).

32. `skipPolicy` optionally configures when an open member turn is
    automatically or manually skipped: `timeout` (a span of at
    most `'1w'`), `away` (a span of at most `'1w'`, or `true` for
    `'60s'`, never applied to the owner), and `owner: true`
    (allowing `conversation.skip(member)` from the owner's scene).

33. A settled member ask delivers an array of reply objects
    (`{ by, text, data?, approval? }`, with `approval` set on
    written approval replies per
    [`ops.68`](#answering-an-approval)) augmented with `endReason`
    (`'completed'`, `'roundCap'`, `'messageCap'`, `'interrupted'`,
    or `'belowQuorum'`), `passed`, `skipped`, and `unanswered`.

34. Returning `after(span, { next })` waits for `span`
    ([`project.19`](#spans-of-time), from `'1s'` to `'366d'`) on
    the drive's clock and delivers `{ at, waited }` as `got`.

35. Elapsed wall-clock time counts while an app is closed, firing
    any overdue `after` wait once when the database next opens.

36. Returning `approvalSettled(approval, { next })` waits until a
    pending approval reaches `'executed'`, `'failed'`,
    `'rejected'`, `'withdrawn'`, or `'uncertain'` — or until an
    `'uncertain'` approval settles to `'executed'` or `'failed'`
    ([`ops.27`](#adapter-reads-writes-and-reconciliation)) — and
    delivers the updated approval record as `got`.

37. Returning `signals({ next })` waits until at least one signal
    arrives and delivers all queued signals in arrival order as
    `got`.

38. Calling `otherConversation.signal(data)` from a flow or owner
    operation sends a JSON payload of at most 64 KiB to a started
    conversation, and is refused with `app_refused` if the target
    has not started or if called on behalf of a guest scene.

39. A conversation queues at most 256 unread signals, and sending
    another before the flow consumes them is refused with
    `app_refused`.

40. Returning `presence({ next })` waits for guest or seated-actor
    presence transitions and delivers an ordered list of
    `{ member, present, at }` events (excluding the owner).

41. At most one strand may wait on `signals` and at most one on
    `presence` at a time, refusing a duplicate wait with
    `app_refused`.

42. Returning `conversation.ask(actor, { next })` runs a model ask
    asynchronously as a wait while other strands proceed, offering
    the topic's operations (without flow-function tools or
    `silent`, `continue`, or `history`) and delivering its replies
    as `got`.

### Asking a model

43. Calling `await conversation.ask(actor, options)` inside a flow
    step sends the actor's persona, any `instructions` prompts,
    conversation history, and the ask's prompt inputs to the
    actor's model and awaits completion.

44. A model ask accepts `instructions` (one or more conversation
    or entry prompt handles), `message` (user-turn text), `data`
    (JSON rendered under keyed headings), `history` (a custom
    slice of `conversation.value.messages`), `tools`, `publish`,
    `silent`, `continue`, `endWith`, `to`
    ([`together.50`](#audience-restricted-messages-and-sub-conversations)),
    `voice`
    ([`voice.27`](#spoken-message-text-spoken-narration-and-read-aloud)),
    and `narration`
    ([`voice.29`](#spoken-message-text-spoken-narration-and-read-aloud)).

45. A model ask with neither `message` nor `data` is refused with
    `app_invalid`, except on the very first ask of a conversation
    whose kind declares `purpose`.

46. One ask performs at most `limits.modelCalls` model requests,
    defaulting to 12.

47. One ask executes at most `limits.toolCalls` tool invocations,
    defaulting to 8.

48. A single model response may stream at most
    `limits.responseBytes` bytes, defaulting to 1 MiB and capped
    at at most 4 MiB.

49. When a model ask hits a limit or a provider call fails, it
    resolves rather than throwing, recording `code` and `reason`
    on the reply while preserving any partial text already
    streamed as an unfinished message.

50. `await conversation.ask(...)` returns an array of reply
    records (`{ by, text, steps, ended?, code?, reason? }`)
    augmented with `endReason` and `held`.

51. By default an ask's reply is published into the conversation
    as a message from `actor`; setting `publish: false` withholds
    publication until `conversation.publish(reply)` is called.

52. `tools` accepts operations (`topic.ops.<name>` or
    `topic.parent.ops.<name>`) and top-level flow functions
    documented with a JSDoc summary and `@param` tags, refusing
    undocumented flow functions at build time.

53. When a model invokes a tool that requires member approval, the
    ask stops immediately with `endReason: 'held'`, places the
    pending approvals in `held`, and publishes any text streamed
    prior to the tool call
    ([`conversations.84`](#message-ordering)).

54. Once the held approvals leave `'pending'` and `'executing'`,
    calling `conversation.ask(actor, { continue: true, tools })`
    resumes the model turn, supplying each approval part's outcome
    as the tool result (marking any `'uncertain'` write as
    unconfirmed so the model does not repeat it).

55. Setting `endWith` to one of the ask's approval-free tools
    forces the model turn to conclude by calling that tool,
    exposes `{ name, input, result }` on `reply.ended`, and
    publishes no message.

56. Passing an array of actors to
    `conversation.ask([actor, …], options)` orchestrates a
    multi-actor exchange governed by `serial`, `rounds`,
    `messages`, and `quorum`.

57. Passing `{ silent: label }` (with `label` 1 to 60 characters)
    runs a single-actor **silent ask** whose reply returns
    privately to the flow without ever creating a conversation
    message.

58. Silent asks are permitted only when the conversation kind
    declares `limits.silentAsks` (`{}` for defaults): `atOnce`
    (default 4, at most 20), `modelCalls` (default 16),
    `toolCalls` (default 16), and `perRound` (default 16, at most
    64).

59. A silent ask rejects flow-function tools and any operation
    requiring approval, naming the disallowed tool.

### Compaction

60. Before a standard ask whose input would exceed the compaction
    threshold of the actor's known model window, Vili summarizes
    older messages using that same actor and model, keeping
    original messages intact for drivers while feeding the summary
    to subsequent model calls.

61. Automatic compaction applies only to asks that read the
    conversation's default history and publish their reply,
    skipping asks with custom `history`, `publish: false`, or
    `silent`.

62. `compaction.at` specifies the trigger threshold as a window
    percentage (`'50%'`, the default), a token count of at least
    1,000, or a two-item list of both (firing on whichever is
    reached first).

63. `compaction.keep` sets how many of the most recent completed
    rounds remain unsummarized, from 0 to 50 and defaulting to 2.

64. Compaction uses the conversation kind's `compact` prompt when
    declared, and Vili's built-in summarization prompt otherwise.

65. Calling `conversation.compact()` triggers compaction
    explicitly from a flow or from the owner's scene.

### Conversation handle inside a flow

66. Inside a flow, `conversation.value` reflects the
    conversation's fields, `messages`, and `approvals` at step
    entry plus any mutations made earlier in the same step.

67. `conversation.value.messages` holds up to the newest 100
    messages, and `await conversation.earlier(limit)` pages up to
    100 older messages at a time, returning `false` when none
    remain.

68. `conversation.update(change)` updates the conversation's own
    fields using the same object, callback, and `null`-clearing
    semantics as `topic.update`
    ([`topics.26`](#reading-and-updating-fields),
    [`topics.29`](#reading-and-updating-fields),
    [`topics.33`](#reading-and-updating-fields)).

69. `await conversation.current()` returns a live snapshot
    containing `value`, `started`, `closed`, `busy`, `error`, and
    `approvals`.

70. `conversation.members` lists the members participating in the
    conversation at the start of the step.

71. `conversation.say(actor, text)` publishes an actor message
    directly from flow text without making a model call.

72. `conversation.say(words, { turn: false })` appends a message
    attributed to the current turn's member without consuming an
    open turn or waking the flow.

73. `conversation.announce(text)` publishes a speakerless
    announcement message into the conversation.

### Conversation handle inside a scene

74. In a scene, a conversation handle reactively exposes `value`
    (fields and messages), `started`, `closed`, `busy`, and
    `error`.

75. `conversation.say(message)` submits a message from the scene's
    member as plain text or `{ text, data }`, with `data` limited
    to at most 64 KiB of JSON.

76. `conversation.update(change)` updates conversation fields from
    the owner's scene and is refused with `app_refused` in a
    guest's scene.

77. `conversation.pass()` relinquishes the scene member's turn in
    the currently open member ask.

78. Only the owner's scene may call `conversation.close()`
    (closing the conversation), `conversation.cancel()` (aborting
    the in-flight model reply), or `conversation.retry()`
    (re-running a failed flow step, refused with `app_refused`
    when no step failed).

### Closing a conversation

79. A flow closes its conversation by returning `close(reason)` by
    itself, publishing `reason` (when given) as the final message.

80. Creating `close()` without returning it, combining `close()`
    with waits, or calling `close()` in the same step as a member
    ask is refused with `app_invalid`.

81. Closing a conversation while an approval raised in it is still
    pending or executing an operation is refused with
    `app_refused`, naming the operation.

82. When a conversation closes (whether by `close()` or by the
    owner), the flow's `onClose` export runs once with `reason`
    and `by` (`'flow'` or `'owner'`), after which the conversation
    remains closed regardless of `onClose`'s outcome.

83. Every mutating action on a closed conversation is refused with
    `app_refused` and the sentence
    `"This conversation is closed."`

### Message ordering

84. Text streamed by a model before a tool call that pauses for
    approval ([`conversations.53`](#asking-a-model)) becomes a
    permanent message of the conversation (unless `publish: false`
    was set), and any text streamed when the ask later resumes
    forms a separate reply and message.

85. Scenes and drives read finished (`said`, `failed`, `cut`)
    messages in the order they finalized, followed by any
    in-progress (`writing`) messages in the order their streams
    began, each moving into finalized order once complete.

## 6. Actors and models

Actor declarations (model-driven, code-driven, or both), model
variants, ordered profile providers and spending caps, the
built-in model table, and token/cost usage tracking. Its rules are
cited as `actors.N`.

### Actor files and definition modes

1. Every actor is declared by `src/actors/<id>.md`, a prompt file
   ([`project.20`](#prompt-files)) whose filename `<id>` is the
   actor's id and whose YAML front matter holds the actor's
   metadata.

2. The front matter of `<id>.md` accepts these keys (plus any
   custom fields declared by `src/actors/collection.yaml`), while
   generation settings (`maxTokens`, `effort`, `thinking`) belong
   on the `persona` prompt block and are refused in front matter
   by name:

| Key | Value | Required |
| --- | --- | --- |
| `title` | human-readable display name of the actor | yes |
| `model` | model identifier or per-variant map ([`actors.6`](#models-and-generation-settings)) | when the actor has a `persona` or makes model calls ([`actors.4`](#actor-files-and-definition-modes)) |
| `description` | plain-text summary of at most 600 characters | no |
| `voice` | voice identifier passed to `speak` ([`voice.10`](#actor-voices)) | no |
| `every` | periodic wake interval ([`project.19`](#spans-of-time), at least `'2s'`) when seated in a topic ([`together.71`](#seated-actors)) | no |
| `group` | actor group name, when `src/actors/collection.yaml` defines `groups` | when `groups` is defined |

3. `<id>.md` may contain at most one prompt block, which must be
   named `persona`, and any other prompt block in an actor file is
   refused by file and prompt name.

4. An actor must be defined by `model` and `persona`, by custom
   `play` code in `src/actors/<id>.code.ts`
   ([`together.75`](#seated-actors-with-custom-play-code)), or by
   both; an actor with neither `<id>.code.ts` nor `model` and
   `persona`, or with `persona` but no `model`, or with `model`
   and no `persona` when `<id>.code.ts` is absent, is refused by
   the build.

5. Calling `conversation.ask(actor, ...)` in a flow on a code-only
   actor that declares no `model` is refused with `app_refused`.

### Models and generation settings

6. `model` is a string of 1 to 200 characters, passed by Vili to
   the profile provider selected for the call
   ([`actors.25`](#routing-through-ordered-profile-providers)).

7. An actor's `model` and each prompt setting (`effort`,
   `thinking`, `maxTokens`) may be either a single value or an
   inline map covering every variant in `app.yaml` (and no
   others), such as `effort: { best: high, economy: medium }`.

8. Model calls for an actor use the settings on its `persona`
   prompt unless an instruction prompt in the same ask specifies a
   higher value ([`conversations.6`](#conversation-prompts)).

9. Models and generation settings belong strictly to actors and
   prompts; attempting to pass a model name, `maxTokens`,
   `effort`, or `thinking` directly on a flow ask is refused with
   `app_refused`.

### Variants

10. `modelVariants` in `app.yaml` declares 1 to 3 distinct variant
    names from `best`, `economy`, and `private`, with `best`
    always listed first.

11. By convention `best` names the author's primary models (and
    default tier), `economy` names lower-cost models, and
    `private` names open-weight models suitable for self-hosted
    servers, without Vili restricting which model names appear
    under each variant.

12. When `app.yaml` omits `modelVariants`, every actor has a
    single model and any per-variant map in the project is refused
    by the build.

13. Each app database stores one active variant, defaulting to the
    app's first declared variant until a driver selects another.

14. The active variant changes only when a driver explicitly
    selects a different variant, never automatically on failure.

15. Calling `useModelVariant()` in a container returns `names`
    (the app's declared variants), `current` (the database's
    selected variant), `supported` (the declared variants whose
    enabled actors' models are all matched by the profile's
    enabled providers), and `choose(name)`.

### Reading actors in scenes and flows

16. Calling `useActors()` returns all enabled actors in the
    database, `useActors(id)` returns that enabled actor or
    `undefined`, and `useActors(ids)` returns the enabled actors
    among `ids` in the order requested.

17. Application code reads an actor as
    `{ id, title, description, voice, fields, group, source, enabled }`
    (with `source` equal to `'shipped'` or `'own'`), never
    exposing its `model` or `persona` text.

18. Flows and operation `run` handlers read the owner's enabled
    actors in the same shape on `app.actors.<id>`.

### Routing through ordered profile providers

19. Every networked capability in an app — chat generation
    (`'chat'`), private-prompt filling (`'prompts'`), batch
    transcription (`'hear'`), live streaming transcription
    (`'listen'`), speech synthesis (`'speak'`), and shared-room
    hosting (`'rooms'`) — routes through the drive's ordered
    `providers` list
    ([`data.5`](#profiles-and-device-local-storage)), with open
    apps naming zero providers and `privatePrompts` apps coupling
    only compiled `'chat'` calls to their declared provider URLs
    ([`actors.34`](#private-prompts)).

20. Authors specify which model each actor requires per variant,
    and while drivers freely choose and order providers on their
    profile, Vili always requests the exact model required for the
    active variant and never substitutes a different model.

21. Model and speech calls for a topic always execute on the
    owner's host regardless of which member triggered the turn; a
    guest's drive never calls a provider.

22. When the owner's `replyLanguage` setting
    ([`data.19`](#settings)) differs from `app.yaml`'s `language`
    ([chapter 3](#3-the-app-file)), Vili prepends a system
    instruction requesting replies in `replyLanguage` ahead of the
    actor's persona and app prompts so an explicit app prompt can
    still override it.

23. Every entry in the ordered `providers` list has an `id`,
    `preset`, `source` (`'profile'` or `'local'`), `address`,
    `enabled` flag, offered `capabilities` and
    `enabledCapabilities` (subsets of `'chat'`, `'prompts'`,
    `'hear'`, `'listen'`, `'speak'`, and `'rooms'`, all offered
    capabilities enabled by default), authentication status
    ([`data.6`](#profiles-and-device-local-storage)), and optional
    model filters or speech model names.

24. A driver may add any number of providers to a profile using
    built-in presets or custom URLs (with `google` accepted as an
    alias for `gemini`), followed at the end of the effective
    priority list by Vili's automatic local `127.0.0.1` rooms
    provider (`source: 'local'`,
    [`command.27`](#vilis-built-in-provider-server-vili-serve)):

| Preset | Endpoint | Capabilities delivered | Configuration |
| --- | --- | --- | --- |
| `openrouter` | OpenRouter API | `chat` (all makers), `hear`, `speak` | API `key` or OAuth sign-in ([`data.7`](#profiles-and-device-local-storage)) |
| `openai` | OpenAI API | `chat` (`openai/*`), `hear`, `speak` | API `key` |
| `gemini` | Google Gemini API | `chat` (`gemini/*` and `google/*`) | API `key` |
| `anthropic`, `xai`, `mistral`, `deepseek`, `qwen`, `zai`, `minimax` | that maker's native API | `chat` (that maker's models) | API `key` |
| `deepgram` | Deepgram API | `hear`, `listen` | API `key` |
| `elevenlabs` | ElevenLabs API | `speak` | API `key` |
| `custom` | any Vili provider URL (`GET /.well-known/vili`, [`command.26`](#vilis-built-in-provider-server-vili-serve)) or OpenAI-compatible `/v1` HTTP URL | capabilities advertised by `/.well-known/vili`, or `chat` (plus `hear` / `speak` when `hears` / `speaks` is set) when `/.well-known/vili` answers `404` | `address`, optional `'none'`, `'key'`, or `'oauth'` auth ([`data.6`](#profiles-and-device-local-storage)), optional `models` (exact names or `<prefix>*` patterns), and optional `hears` and `speaks` model names |
| `local` | in-process `127.0.0.1` `vili serve` ([`command.27`](#vilis-built-in-provider-server-vili-serve)) | `rooms` | automatic fallback at the end of the list whenever no earlier enabled provider delivers `'rooms'` |

25. For any capability request, Vili walks enabled and
    authenticated `providers`
    ([`data.6`](#profiles-and-device-local-storage)) in priority
    order and selects the first entry whose `enabledCapabilities`
    includes that capability (and matches the actor's model and
    media kinds for `'chat'`), falling back on pre-stream `404` or
    `501` responses from `custom` providers.

26. Once a selected provider begins streaming output or returns an
    authentication, quota, validation, or upstream failure other
    than pre-stream `404` or `501`, Vili does not fall back to
    later providers.

27. Every HTTP inference request Vili sends to a `custom` provider
    includes `x-vili-actor` (when called for an actor) and
    `x-vili-session` (when called within a conversation).

28. If no enabled provider on the owner's profile supports the
    model and features required by a chat call under the active
    variant (including when every attempted `custom` provider
    answers `404` or `501` before streaming), Vili fails the call
    with `call_unpaid`, naming the unsupported model and active
    variant.

29. If the owner's profile has a spending cap of `0` or its
    recorded spend has reached or exceeded its spending cap
    ([`data.10`](#profiles-and-device-local-storage)), Vili makes
    no network call and fails the model or speech call with
    `call_unpaid`.

30. Vili retries a request on the selected provider only when it
    returns a transient rate-limit or retryable status before
    streaming begins, failing softly with the provider's error
    message otherwise ([`conversations.49`](#asking-a-model)).

31. Cancelling an in-flight model call
    ([`conversations.78`](#conversation-handle-inside-a-scene))
    aborts the HTTP stream and preserves any text already received
    ([`conversations.49`](#asking-a-model)).

### Private prompts

32. When `app.yaml` declares `privatePrompts`, `vili build` omits
    all prompt texts and per-prompt hashes from `dist/app.mjs` and
    `dist/web/` — retaining only prompt paths, `{{slot}}` names,
    generation settings, byte/token lengths for window checks
    ([`actors.38`](#built-in-model-metadata-table)), and an opaque
    random `promptsId` — and writes the full texts to
    `dist/prompts.json`.

33. In a compiled `privatePrompts` build, every `'chat'` request
    omits raw app prompt text from `system` and tools, sending
    structured slot bindings and Vili's own system disclosures
    under `viliPrompts` (`{ app, promptsId, system, tools }`)
    instead.

34. Compiled `'chat'` calls carrying `viliPrompts` route
    exclusively to an enabled provider matching one of
    `app.yaml`'s `privatePrompts` URLs that delivers `'chat'` and
    `'prompts'` (using the profile's auth and `spendingCap`, or
    calling directly when `auth` allows `'none'`, and failing with
    `call_unpaid` naming the `privatePrompts` URLs otherwise),
    while non-chat capabilities remain uncoupled and `vili dev` /
    `vili test` fill prompts locally from `src/`.

35. `fillPrivatePrompts(call, prompts)` from `@viliai/vili`
    validates a `viliPrompts` request against a
    `dist/prompts.json` object, refuses mismatched apps, non-empty
    `system`, or invalid prompt paths or slots with `app_refused`
    (never including prompt text in errors), and returns the
    filled request with `viliPrompts` removed.

### Built-in model metadata table

36. Vili ships a built-in metadata table for models known across
    its supported providers, recording each model's `window`
    (maximum input tokens), `output` (maximum output tokens), and
    `price`.

37. A model's `price` is
    `{ input, output, cacheRead, cacheWrite }` in US dollars per
    million tokens, with omitted cache rates defaulting to
    `input`.

38. If a model call's measured input exceeds its model's known
    `window`, Vili does not send the request and fails the ask
    softly ([`conversations.49`](#asking-a-model)).

39. For a model absent from the built-in table, Vili enforces no
    input-window cap and runs automatic compaction only when
    `compaction.at` specifies an explicit token count
    ([`conversations.62`](#compaction)).

### Usage and cost accounting

40. Every model or speech call — whether routed to a built-in
    preset or a `custom` provider — records a dollar cost equal to
    the `costUsd` reported by that provider, or its token usage
    multiplied by the model's built-in `price` when unreported, or
    `0` when neither is known, adding every recorded amount to the
    owner profile's spend
    ([`data.10`](#profiles-and-device-local-storage)).

41. Calling `usage.estimate(actor, { input, output })` on a topic
    or conversation returns the estimated dollar cost for those
    token counts at the actor's built-in model `price`, or `null`
    when the model's price is unknown.

42. `usage` on a topic or conversation reports only the model and
    speech calls executed on the reading drive's profile.

43. `usage.totals()` returns `calls` (including in-flight calls),
    `inputTokens`, `outputTokens`, `cacheReadTokens`,
    `cacheWriteTokens`, `reasoningTokens`, `costUsd`, and, when
    silent asks ran, `silentAsks` keyed by label
    (`{ calls, costUsd }`).

44. `usage.list({ offset, limit })` returns model and speech call
    records newest first (`limit` 1 to 100, defaulting to 50),
    each containing `kind` (`'model'`, `'hear'`, or `'speak'`),
    `key`, `model`, `started`, `finished`, `outcome` (`'running'`,
    `'completed'`, `'cancelled'`, `'model'`, `'limit'`, or
    `'interrupted'`), token counts, `costUsd`, and `toolCalls`.

45. `usage.get(key)` returns the single call record with that
    `key`, or `null` if none exists.

46. `conversation.usage.messages({ limit })` returns up to `limit`
    model-authored messages newest first (default 50, at most
    500), each with `id`, `model`, and `effort`.

## 7. Operations, adapters, and approvals

Operations, external service adapters, origin-locked `.read()` and
crash-safe `.write()` reconciliation, pre-flight `check` and `run`
execution, approval policies, multi-part approvals, the three
answer mechanisms, standing permissions, and withdrawal. Its rules
are cited as `ops.N`.

### Declaring and calling operations

1. Vili supports two kinds of operations: custom operations
   authored in `src/ops/`, and Vili's built-in `set` operation for
   field writes ([`topics.42`](#the-built-in-set-operation)).

2. Each custom operation consists of `<name>.yaml` and `<name>.ts`
   directly in `src/ops/` or inside one group subfolder
   `src/ops/<group>/`, and omitting either file is refused by the
   build, naming the missing file.

3. Operation names and group folder names each start with an ASCII
   letter or `_` followed by at most 63 ASCII letters, digits,
   `_`, or `-`, never equal `set`, and group operations are
   referenced as `<group>.<name>`.

4. `<name>.yaml` accepts only the keys in this table, and any
   other key is refused by the build, naming it:

| Key | Value | Required |
| --- | --- | --- |
| `description` | plain-text explanation shown to models and in approvals, 1 to 4,000 characters | yes |
| `input` | map of input parameter names to JSON Schemas | no |
| `approval` | who must approve calls to this operation and which extra answer modes apply ([`ops.36`](#approval-policies-and-implied-consent), [`ops.69`](#answering-an-approval)) | no |
| `writes` | name of the declared adapter ([`ops.9`](#adapters-and-external-service-authentication)) that this operation mutates via `.write()` ([`ops.21`](#adapter-reads-writes-and-reconciliation)) | when calling `.write()` |

5. `<name>.ts` exports `run(input, ctx)` and may optionally export
   `check(input, ctx)` (plus `reconcile(input, ctx)` when `writes`
   is declared,
   [`ops.26`](#adapter-reads-writes-and-reconciliation)),
   executing on the owner's host.

6. Code and models in a topic may invoke `set` plus only the
   operations listed under `ops` in that topic kind's
   `topic.yaml`, refusing any unlisted operation by name.

7. Operations are invoked uniformly across scenes, flows, and
   operation `run` handlers as `topic.ops.<name>(input)` or
   `topic.ops.<group>.<name>(input)`.

8. Operations are exposed to models via an ask's `tools` list
   ([`conversations.52`](#asking-a-model)) and to drives via scene
   actions ([`scenes.44`](#actions-and-live-controls)).

### Adapters and external service authentication

9. Each external service adapter is declared by
   `src/adapters/<name>.yaml` (`<name>` matching
   [`project.9`](#src)), with at most 32 adapters per app.

10. `src/adapters/<name>.yaml` accepts only the keys in this
    table, refusing any unknown key or combining `keys` and
    `oauth` at build time by file and key:

| Key | Value | Required |
| --- | --- | --- |
| `title` | human-readable service name shown to drivers, 1 to 120 characters | yes |
| `address` | one origin URL, or a map of 1 to 16 endpoint names to origin URLs ([`ops.11`](#adapters-and-external-service-authentication)) | yes |
| `keys` | map of 1 to 16 secret names (`[A-Za-z][A-Za-z0-9_]{0,63}`) to `{ title?, header?, prefix? }` ([`ops.12`](#adapters-and-external-service-authentication)) | no |
| `oauth` | `{ authorize, device?, token, revoke?, clientId, scopes? }` ([`ops.13`](#adapters-and-external-service-authentication)) | no |

11. Every adapter origin URL must use `https://` on a public host
    or `http://localhost:<port>` / `http://127.0.0.1:<port>` with
    no path, query, fragment, or userinfo, refusing any other URL
    at build time.

12. Under `keys`, each secret entered by a driver (1 to 4,096
    characters) is injected into `header` after optional `prefix`
    (refusing reserved header names at build time), or kept solely
    for in-vault HMAC signing when `header` is omitted
    ([`ops.18`](#adapter-reads-writes-and-reconciliation)).

13. Under `oauth` (`clientId` up to 256 characters, `scopes` up to
    64 unique names, clean `https://` or loopback endpoints), Vili
    runs PKCE Authorization Code or RFC 8628 Device Code sign-in,
    refreshes `accessToken` automatically, and sends
    `Authorization: Bearer`
    ([`data.8`](#profiles-and-device-local-storage),
    [`data.9`](#profiles-and-device-local-storage)).

14. Adapter secrets and OAuth tokens live solely in the profile's
    local database (`VILI_DATA` or `IndexedDB`,
    [`data.1`](#profiles-and-device-local-storage)), never enter
    revisions or guest copies, are never readable in raw form by
    app code, and travel exclusively to that adapter's origins.

15. Calling `useAdapters()` in a container returns a list part for
    all adapters declaring `keys` or `oauth`, exposing `id`,
    `title`, `auth` (`'keys'` or `'oauth'`), `connected`,
    `connect`, and (when connected) `disconnect`
    ([`scenes.56`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)).

16. Invoking `.read()`, `.write()`, or `.hmac()` on an
    authenticated adapter whose credentials are missing or signed
    out on the owner's profile makes no network request and fails
    with `adapter_unconnected`, naming the adapter's `title`.

### Adapter reads, writes, and reconciliation

17. `ctx.adapters.<name>` exposes `read(path, init?)`,
    `write(path, init?)`, and `hmac(key, message, options?)` for
    each declared adapter, executing on the owner's host with the
    owner's stored credentials ([`ops.34`](#run-and-check)).

18. Calling
    `await ctx.adapters.<name>.hmac(key, message, options?)` signs
    `message` (`string` or `Uint8Array`) inside Vili's vault with
    secret `key` using HMAC `SHA-256` (default), `SHA-384`, or
    `SHA-512` and returns `'hex'` (default), `'base64'`, or
    `'base64url'`, refusing unknown keys with `app_invalid`.

19. In `read` and `write`, `path` starts with `/` without `..`
    segments or a scheme, `init.at` selects a map origin (required
    for maps, refused with `app_invalid` otherwise), redirects are
    refused, and payloads cap at 1 MiB sent, 4 MiB received, and
    `'30s'` `init.timeout` (at most `'2m'`).

20. `ctx.adapters.<name>.read(path, init?)` runs any number of
    times in `check`, `run`, or `reconcile` using `GET` (default),
    `HEAD`, or `POST` (refusing other methods with `app_invalid`),
    returning `{ status, headers, data }` on `200` to `299` and
    throwing an `Error` with `status` and `data` otherwise.

21. `ctx.adapters.<name>.write(path, init?)` may be called at most
    once per `run`, and only inside `run` of an operation whose
    `<name>.yaml` sets `writes: <name>` (refused with
    `app_refused` elsewhere or on a second `.write()`, and refused
    at build time if `writes` names an unknown adapter).

22. An operation declaring `writes` defaults `approval` to `owner`
    when omitted (refusing `approval: self` at build time) and
    always records a topic approval entry — even when satisfied
    immediately by an initiating press or standing `always`
    permission
    ([`ops.47`](#immediate-execution-versus-pending-approvals)).

23. `ctx.adapters.<name>.write(path, init?)` accepts `POST`
    (default), `PUT`, `PATCH`, `DELETE`, `GET`, or `HEAD`,
    returning `{ status, headers, data }` on `200` to `299` and
    throwing a deterministic failure `Error` (with `status` and
    `data`) whenever any non-2xx HTTP status response arrives.

24. Right before transmitting `.write()` over the network, Vili
    persists an in-flight write-intent record keyed by
    `ctx.callId` in the owner's database, never re-sending an
    already-dispatched `callId` on crash recovery or flow replay
    ([`conversations.27`](#flow-functions-and-strands)).

25. If `.write()` receives no HTTP status response due to a
    timeout, transport drop, or host stop after pre-write
    journaling, Vili aborts `run`, marks the part and approval
    `'uncertain'` (leaving later parts `'not-run'`), and throws
    `"<name> is uncertain and awaits reconciliation."` with
    `error.approval`.

26. An operation declaring `writes` may export
    `reconcile(input, ctx)` in `<name>.ts` (restricted to
    read-only `.read()` and `.hmac()` calls, refusing `.write()`
    or topic writes with `app_refused`), returning
    `{ outcome: 'executed', result? }` or
    `{ outcome: 'failed', reason? }`.

27. Upon entering `'uncertain'`, Vili immediately runs `reconcile`
    once when exported: `'executed'` settles the part and approval
    to `'executed'` (keeping trailing parts `'not-run'`),
    `'failed'` settles them to `'failed'`, and an error or absent
    `reconcile` leaves them `'uncertain'`.

28. While any approval on a topic remains `'uncertain'` for an
    adapter, calling another operation with `writes` for that
    adapter runs the uncertain operation's `reconcile` first (when
    exported) and refuses the new call with `app_conflict`, naming
    the uncertain operation, if it stays `'uncertain'`.

29. On an `'uncertain'` approval in the owner's scene,
    `approval.reconcile()` (exposed when `reconcile` is exported)
    re-runs reconciliation and `approval.dismiss()` manually
    settles the part and approval as `'failed'`, refusing calls
    from flows, guests, or non-`'uncertain'` approvals with
    `app_refused` or `app_conflict`.

### `run` and `check`

30. `run(input, ctx)` receives schema-validated `input` and
    returns a JSON result (or `undefined`); throwing an error
    fails the operation call with the thrown message.

31. `check(input, ctx)` performs read-only validation and returns
    either `true` or `{ refused: sentence }`.

32. Vili runs `check` when a drive checks an action wrapping the
    operation ([`scenes.44`](#actions-and-live-controls)), before
    creating a pending approval, and again immediately before
    `run`, aborting with `sentence` without creating an approval
    whenever `check` refuses.

33. `ctx` provides `app`, `topic`, `settings` (the owner's), `at`,
    `callId` (a deterministic id for this invocation across crash
    replays), `adapters`
    ([`ops.17`](#adapter-reads-writes-and-reconciliation)),
    `approval` (when executed under an approval), `by` (the
    pressing member, if any), and `child` (`{ kind, id }` via
    `topic.parent.ops`,
    [`topics.60`](#parent-capabilities-handed-to-a-child-childkinds)).

34. Custom operations always run on the topic owner's host,
    whereas `set` on a private (`shared: false`) field runs on
    that member's own profile.

35. An operation's `run` never suspends to wait for member input
    ([`ops.52`](#immediate-execution-versus-pending-approvals)).

### Approval policies and implied consent

36. An operation's `approval` specifies who must authorize each
    call: omitted (no approval needed, except `writes` defaulting
    to `owner` per
    [`ops.22`](#adapter-reads-writes-and-reconciliation)),
    `owner`, `all-members` (every active member of the topic), or
    `self` (the target member of the call).

37. On both operations and fields, `approval` is written either as
    that policy string or as `{ by, answers }`
    ([`ops.69`](#answering-an-approval)).

38. When a drive presses an action ([`vocabulary.30`](#scenes)),
    Vili attributes the press solely to that drive's seat without
    inspecting what sits behind the drive.

39. An operation call invoked synchronously or asynchronously by
    an action's handler during a press has that pressing member as
    its initiator, whereas calls from scene rendering, flows,
    model tool calls, or nested operation `run`s have no
    initiating member.

40. If an operation requires approval from the member who
    initiated the call via a press, that press itself satisfies
    their approval without prompting them again.

41. A `self` operation initiated by a member's press targets that
    member automatically, while any other call must pass
    `topic.ops.<name>(input, { for: member })` or be refused with
    `app_refused`.

42. Operations with `approval: self` cannot be offered to models,
    and including one in an ask's `tools` is refused, naming the
    operation.

43. A seated actor is asked for approval like any other active
    member and answers through `yes` or `no` on the approval part
    in its scene ([`ops.66`](#answering-an-approval)), driven by
    its model or `play` code ([`together.70`](#seated-actors),
    [`together.77`](#seated-actors-with-custom-play-code)).

44. Custom operations with no `approval` policy can be triggered
    from scenes only by the owner, and a guest's press is refused
    with `app_refused`.

45. Field writes through `set` follow the field's effective
    `approval` rules ([`topics.17`](#fields) to
    [`topics.19`](#fields)).

### Immediate execution versus pending approvals

46. An operation call requiring no approval runs immediately
    without creating an approval record and resolves to `run`'s
    return value.

47. When an operation requires approval and every required
    member's approval is already satisfied by an initiating press
    ([`ops.40`](#approval-policies-and-implied-consent)) or a
    saved permission ([`ops.74`](#standing-permissions-always)),
    the operation runs immediately (recording a topic approval
    entry when `writes` is declared,
    [`ops.22`](#adapter-reads-writes-and-reconciliation)) and
    resolves to its result.

48. When at least one required member has not yet approved, Vili
    records a `pending` approval on the topic and
    `topic.ops.<name>(input)` throws
    `"<name> waits for approval."` with the pending approval
    attached as `error.approval`.

49. An operation call rejected by `check` or throwing in `run`
    rejects with that error sentence.

50. Approving an operation authorizes only the operation calls
    displayed in that approval; any operation called inside `run`
    evaluates its own approval requirement fresh with no
    initiating member.

51. If a nested operation call inside `run` throws a
    pending-approval error and `run` does not catch it, `run`
    fails with that sentence while keeping any writes already
    committed before it.

52. Only a flow can suspend across a pending approval, by
    returning `approvalSettled(approval, { next })`
    ([`conversations.36`](#waits)) and resuming a held model ask
    via `continue: true` ([`conversations.54`](#asking-a-model)).

### Multi-part approvals

53. Every approval belongs to its topic whether raised in a scene
    or in a conversation, and outlives any single scene read.

54. An approval contains one or more **parts** in call order, each
    representing a single operation invocation.

55. Calls raised together for the same set of approving members
    form one multi-part approval: the tool calls of one model
    response targeting the same approvers, the fields of one
    `topic.update` ([`topics.44`](#the-built-in-set-operation)),
    or a list passed to `topic.propose`.

56. Inside a flow, `topic.propose([call, …])` bundles up to at
    most 256 deferred calls created via
    `topic.ops.<name>.with(input)` into a single pending approval
    and returns it (holding any no-approval calls in the batch
    alongside the rest).

57. `topic.propose` is refused with `app_refused` if none of its
    calls requires approval or if its calls require approval from
    different sets of members.

58. Approving (`yes`) may exclude individual parts by index or
    name, whereas rejecting (`no`) rejects the entire approval.

59. When multiple members must approve, a single rejection settles
    the approval as `'rejected'`, and once all required members
    approve, only parts kept by every approver execute.

60. Kept parts run sequentially in declaration order; if a part
    fails or becomes `'uncertain'`
    ([`ops.25`](#adapter-reads-writes-and-reconciliation)),
    remaining parts are marked `'not-run'` while earlier completed
    parts stay committed.

61. Each part records an `outcome` of `'executed'` (with
    `result`), `'failed'` (with `reason`), `'uncertain'`,
    `'left-out'`, or `'not-run'`.

62. An approval's `status` transitions from `'pending'` to
    `'executing'` and reaches `'executed'` (all kept parts
    succeeded, or reconciled after `'uncertain'`), `'failed'` (a
    kept part failed or was dismissed), `'uncertain'`
    ([`ops.25`](#adapter-reads-writes-and-reconciliation)),
    `'rejected'`, or `'withdrawn'`.

63. If a field targeted by a pending approval part changes before
    the approval executes, Vili clears prior member answers,
    populates `approval.changed` with each modified field's new
    value, and asks the required members again.

64. Vili automatically withdraws a pending approval
    (`status: 'withdrawn'`) if any of its operations or the app's
    build changes, or if its initiating member is removed from the
    topic.

### Answering an approval

65. Only a member listed in an approval's required set may answer
    it, using one of three mechanisms: pressing an action on the
    approval, submitting a written reply on the approval, or
    flow-mediated `reading` of a member message.

66. A member answers by press via the `yes` or `no` action on the
    Libretto `approval` part
    ([`scenes.54`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)),
    or in container action code via `approval.accept({ exclude })`
    or `approval.reject()` during that member's press (refused
    with `app_refused` outside a required member's press).

67. A `reply` action is exposed on a pending approval only when a
    conversation raised the approval and currently has an open
    member ask naming that member.

68. Submitting `reply` on an approval delivers the text to the
    flow as a member reply tagged with `approval`
    ([`conversations.33`](#waits)) while leaving the approval
    `'pending'` for the flow to withdraw, replace, or settle via
    `reading`.

69. Under `approval` in `<name>.yaml` or `topic.yaml`, `answers`
    lists any extra answer mechanisms enabled beyond press and
    written reply: `[reading]` or `[]` (the default), refusing any
    other entry by name.

70. When `reading` is enabled, a flow may call
    `approval.accept({ from, exclude })` or
    `approval.reject({ from })` using a member reply `from` from
    its latest member ask.

71. Vili accepts a flow's `reading` decision only if `from` was
    authored by that required member after the approval was
    created (or last reset by [`ops.63`](#multi-part-approvals))
    and has not answered another approval, refusing any invalid or
    missing `from` with `app_refused`.

72. Flow `reading` is permitted on a multi-part approval only when
    every part's operation enables `reading`.

### Standing permissions (`always`)

73. When approving by press, a required member may pass
    `always: 'topic'` or `always: 'kind'` (on the approval part's
    `yes` action or `approval.accept({ always })`), which cannot
    be granted through `reading` or written replies.

74. A saved `always` permission authorizes all future calls to the
    kept parts' operations in that specific topic (`'topic'`) or
    across every topic of that kind (`'kind'`), regardless of
    arguments or caller.

75. Subsequent operation calls skip prompting any member covered
    by a matching permission, running immediately when all
    required members are covered
    ([`ops.47`](#immediate-execution-versus-pending-approvals)).

76. A standing permission remains active until the driver revokes
    it ([`ops.78`](#standing-permissions-always)), a new build
    alters the operation's declaration, or — for a `'topic'`
    permission — that topic is deleted.

77. Calling `usePermissions()` in a container returns a part
    representing the open profile's saved permissions for this app
    ([`scenes.55`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)).

78. Each item in `usePermissions()` describes one standing
    permission by operation and scope (`topic` or `kind`) and
    exposes a `revoke` action to remove it.

79. Saved permissions are visible exclusively to drives on that
    profile and are never readable by other members, including the
    topic owner.

### Withdrawing a pending approval

80. Calling `approval.withdraw()` cancels a `'pending'` approval
    as `'withdrawn'`, and is permitted only from a press by the
    member who initiated it or from the flow of the conversation
    that raised it (refused with `app_refused` otherwise).

81. Attempting to answer or withdraw an approval whose status is
    no longer `'pending'` is refused with `app_conflict`.

### Reading approvals in code

82. Application code reads an approval record with `id`, `topic`,
    `conversation` (if raised in one), `parts`
    (`[{ op, description, input, outcome }]`), `createdAt`,
    `status`, `requester`, `required`, `answers` (recording
    `press`, `reading`, `start` for
    [`ops.40`](#approval-policies-and-implied-consent), or `ahead`
    for [`ops.74`](#standing-permissions-always)), `changed`
    ([`ops.63`](#multi-part-approvals)), `reason`, and `actor`
    (when raised by a model tool call).

83. Every member sees approvals requesting them or initiated by
    their press, the owner sees all approvals on the topic, and
    guests see additional approvals according to the topic's
    history policy ([`together.48`](#pre-join-history-policies)).

84. In a scene, `topic.approvals` exposes all currently
    `'pending'`, `'executing'`, or `'uncertain'` approvals visible
    to the member plus the 20 most recently settled ones, in
    creation order.

85. `topic.hasEarlierApprovals` indicates whether older settled
    approvals exist, and `topic.earlierApprovals(limit)` loads up
    to `limit` older approvals (default 20, at most 100).

86. `conversation.approvals` exposes the subset of
    `topic.approvals` raised by that conversation.

87. In a flow or operation `run`,
    `app.approvals.executed({ op, since })` returns all approvals
    across the database containing an executed part for `op` since
    timestamp `since`.

## 8. Scenes

Scene declarations and routes, synchronous containers, tree parts,
actions and live controls, action drafts, Libretto node
serialization, navigation and middleware, the shared layout, and
the error scene. Its rules are cited as `scenes.N`.

### Scene files

1. Every scene consists of two files in `src/scenes/` named after
   its id — `<id>.yaml` and `<id>.ts` — and a missing partner file
   or stray file in `src/scenes/` is refused by the build, naming
   it.

2. Every app must define a `home` scene whose route is `/`.

3. An app may declare at most 64 scenes.

4. `<id>.ts` exports the scene's container function as its default
   export.

### Scene declaration and addresses

5. `<id>.yaml` accepts only the keys in this table, and any
   unknown key is refused by the build, naming it:

| Key | Value | Required |
| --- | --- | --- |
| `title` | human-readable scene title, 1 to 120 characters | yes |
| `route` | path pattern of at most 2,000 characters | yes, except on `errorScene` and `invitationScene` ([`scenes.70`](#the-error-scene), [`together.28`](#joining-and-leaving)) |
| `params` | map of route parameter names to JSON Schemas | when `route` contains parameters |
| `query` | map of optional query parameter names to JSON Schemas | no |

6. A `route` begins with `/` and consists of `/`-joined segments:
   static words (1 to 60 characters from ASCII letters, digits,
   `.`, `_`, `~`, or `-`, excluding `.` and `..`), named
   parameters (`:name`), and an optional trailing catch-all
   parameter (`*name`).

7. `params` must define a primitive JSON Schema (`string`,
   `number`, `integer`, or `boolean`, and `string` for `*name`)
   for every parameter in `route` and for no other name.

8. `query` defines optional primitive JSON Schemas (`string`,
   `number`, `integer`, or `boolean`) under names disjoint from
   `params`.

9. A scene's concrete address is formed by substituting `params`
   into `route` and appending `?` with any present `query` values
   in the order declared in `query`.

10. Navigating to a scene or constructing a link to it with any
    parameter not declared in its `params` or `query` is refused,
    naming the unexpected key
    ([`scenes.58`](#links-sidebars-and-libretto-node-mapping),
    [`scenes.62`](#navigation-middleware-and-layout)).

### Route matching

11. Among routes matching an address (case-insensitive on static
    words, type-valid on `params` and `query`, and rejecting any
    `.` or `..` segment), Vili opens the highest-scoring route:
    `+8` per static word, `+6` per `:name` parameter, and `-1` for
    a trailing `*name` catch-all.

12. Two scenes whose routes can match the same address at an equal
    score are refused by the build, naming both files.

13. Requesting an address that matches no route opens the error
    scene with code `gone` ([`scenes.71`](#the-error-scene),
    [`command.36`](#libretto-protocol-behavior)).

14. A topic kind's `scene` ([`topics.6`](#topic-kind-declaration))
    names the scene that displays topics of that kind (taking the
    topic's id as its single route parameter, or none for `root`),
    which is also where newly joined guests land
    ([`together.30`](#joining-and-leaving)).

### Containers

15. A container is a synchronous TypeScript or JavaScript function
    of any complexity that receives the scene's resolved
    parameters as its single argument and returns a plain object
    representing the scene's tree.

16. Vili re-executes the container on every scene read with the
    current address parameters, retaining no local variables from
    one execution to the next.

17. Hooks ([`sdk.4`](#viliaivili-hooks)) may be called anywhere
    during a container's synchronous execution, and Vili tracks
    every value read through hooks while the drive holds that
    scene open.

18. Persistent or shared state lives in topic fields and settings,
    view state (such as filters, tabs, or steps) lives in route
    and query parameters
    ([`scenes.9`](#scene-declaration-and-addresses)), and
    unsubmitted action inputs live in per-drive action drafts
    ([`scenes.49`](#action-drafts)).

19. Placing a bare function directly inside a returned tree is
    refused, instructing the author to wrap it with `action`.

20. Calling a `use*` hook inside an action's `run` or a live
    control's `set` is refused; handlers close over handles
    obtained while the container ran.

21. Vili rebuilds an open scene's tree after any press in that
    scene and whenever reactive state read during its last
    container run changes.

22. A container receives its own scene parameters solely through
    its function argument, with no hook returning them.

23. Calling `useClock()` returns `{ now() }`, which reads the
    current ISO 8601 timestamp from the drive's clock
    ([`command.23`](#vili-test-and-programmatic-driving-viliaivilitesting)).

24. The build refuses a container file (or any local module it
    imports) by file and line if it uses JSX, imports React or
    Solid, accesses browser DOM globals, performs direct network
    or filesystem I/O, starts timers, or calls `Date` or
    `Math.random`.

### Trees and parts

25. A tree is a plain object whose entries (**parts**) preserve
    their insertion order when serialized into the root Libretto
    `group`.

26. Part keys must start with an ASCII letter followed by ASCII
    letters, digits, `_`, or `-`, neither keys nor row `id`s may
    start with `$`, and the top-level keys `params`, `children`,
    `ref`, and `vili` are reserved and refused by name.

27. Every part in a tree must be `null`/`undefined`, a primitive
    (`string`, `boolean`, finite `number`), a list, a group, an
    action, a live control, `image`, `data`, `link`, `sidebar`, a
    conversation, topic approvals, `usePermissions()`,
    `useAdapters()`, `topic.sharing`, `useActiveVoice()`,
    `useProfile()`, `useProfiles()`, `useInvitation()`, or
    `useError()`; any other value (such as a raw topic handle) is
    refused by key with guidance on what to return.

28. While a scene remains open at an address, each key must keep a
    consistent part kind (aside from becoming `null` or
    `undefined` when absent), refusing kind changes by naming both
    kinds.

29. `null` and `undefined` represent an absent part, serialized as
    a `null` Libretto `value`.

30. A list array must contain either primitive values alone or row
    objects alone, refusing mixed arrays.

31. Every row object in a list holds parts under valid keys plus
    an `id` (non-empty string or finite number, serialized as a
    string not starting with `$`); duplicate row `id`s or rows
    containing actions or live controls without an `id` are
    refused.

32. A nested plain object of parts forms a `group`.

33. `data(json, { title, description })` creates an opaque JSON
    `data` part that requires a non-empty `description` sentence.

34. `image({ title, description, src })` creates an `image` part
    requiring a `description` sentence and accepting an optional
    `title` and `https://` or `data:` `src`.

35. `value(v, { title, description, format })`,
    `group(parts, { title, description })`, and
    `list(items, { title, description })` attach optional Libretto
    display metadata to primitives, groups, and lists.

### Actions and live controls

36. `action(run, options)` is the sole constructor for scene
    actions, where `run(args, meta)` executes on press with the
    action's validated input object.

37. At build time Vili extracts the action's input JSON Schema
    from `run`'s TypeScript parameter type and its output JSON
    Schema from `run`'s explicit return type, refusing
    unrepresentable types by name.

38. `options` requires `description` (a sentence or a function of
    current draft values) and optionally accepts `title`, `off` (a
    non-empty reason disabling the action), `effect` (`'read'` or
    `'destroy'`), `check`, `params`, and `submits`.

39. An action with `off` remains in the tree with `off` populated,
    and pressing it is refused with Libretto code `off` and that
    sentence.

40. Pressing or checking an action whose arguments fail
    schema/`params` validation or for which `check(args)` returns
    refusal messages is refused with Libretto code `invalid` and
    per-argument `issues`, without invoking `run`.

41. Specifying `submits` (a map of submit names to
    `{ title, description }`) serializes the action as a `group`
    of per-submit actions and passes `{ submit }` as `run`'s
    second argument.

42. While `run` is in flight, Vili marks the action `off` so
    concurrent presses on it are refused with `off`.

43. A successful press answers `{ taken: true }` (with `value`
    when a return type is declared), whereas an uncaught error in
    `run` refuses the press with its sentence and code
    ([`limits.2`](#refusals)).

44. Passing an operation handle to
    `action(topic.ops.<name>, options)` derives the action's input
    schema and default description from the operation and wires
    Libretto `check` requests to the operation's `check`
    ([`ops.32`](#run-and-check)).

45. If an action declared with `effect: 'read'` creates, updates,
    or deletes a topic, mutates fields, settings, collections, or
    variants, sends a message, starts a conversation, or invokes
    an operation, the press is refused with `app_refused`, naming
    the action.

46. `params` refines action input fields by name via `text`,
    `number`, `flag`, `choice`, `choices`, or `date` (or plain
    `{ title, description, required, value, min, max, choices }`),
    refusing any helper whose kind mismatches the TypeScript
    parameter type.

47. Calling `text`, `number`, `flag`, `choice`, `choices`, or
    `date` directly as a tree part with
    `{ value, set, check, title, description }` creates a **live
    control** serialized as a Libretto `field` whose `set` action
    validates `check` and applies updates sequentially.

48. Passing `set` inside an action's `params` entry is refused.

### Action drafts

49. Vili retains server-tracked in-progress action draft values
    per drive and concrete scene address across navigations while
    the drive remains open.

50. Draft values for an action clear when its press succeeds, when
    cleared by the driver, or when the drive closes, capping
    retained draft scenes at at most 16 recent addresses per
    drive.

### Conversations, approvals, permissions, adapters, and sharing in trees

51. Returning a conversation handle (or wrapping it with
    `conversation(handle, { title, description, multiline, ... })`)
    serializes a Libretto `conversation` part containing its
    messages, open status, open member `floor`, waiting
    `approvals` for this member, optional `voice` group
    ([`voice.22`](#voice-in-the-libretto-tree)), `unread` count
    when positive, and usable conversation actions.

52. On a serialized `conversation`, `say` carries `off` whenever
    the conversation is open without a turn for this seat, and
    secondary actions (`pass`, `skip`, `compact`, `retry`,
    `close`, `cancel`, `leave`, `markRead`, `mute`, `unmute`,
    `readAloud`, `stopReading`) appear as own node members only
    while currently usable.

53. Each serialized message in a Libretto `conversation` contains
    `id`, `text`, `status` (`'writing'`, `'said'`, `'failed'`, or
    `'cut'`), optional `speaker`, optional `reason`, `own` (`true`
    for this member), optional `only`
    ([`together.52`](#audience-restricted-messages-and-sub-conversations)),
    and `ai` (`true` for models and seated actors), ordered per
    [`conversations.85`](#message-ordering).

54. Returning `topic.approvals` or `conversation.approvals`
    serializes a `list` of Libretto `approval` parts, each
    exposing `id`, `summary`, `parts`
    (`[{ op, description, input, outcome }]`), optional `changed`
    ([`ops.63`](#multi-part-approvals)), and each action currently
    valid for this member (`yes` with optional `exclude` and
    `always`, `no`, `reply`, `withdraw`, `reconcile`, and
    `dismiss`).

55. Returning `usePermissions()`
    ([`ops.77`](#standing-permissions-always)) serializes a `list`
    of `group` rows, each holding `id`, `title`, `op`, `scope`
    (`{ topic }` or `{ kind }`), and a `revoke` action.

56. Returning `useAdapters()`
    ([`ops.15`](#adapters-and-external-service-authentication))
    serializes a `list` of `group` rows, each holding `id`,
    `title`, `auth` (`'keys'` or `'oauth'`), `connected`,
    `connect`, and (when `connected` is `true`) `disconnect`.

57. Returning `topic.sharing`
    ([`together.10`](#shared-topics-and-seats)) serializes `null`
    for guests and, for the owner, a `group` holding `name`
    (`field`), optional `history` (`field` when `sharing.history`
    is `choose`), `seats` (rows with `id`, `label`, `member`,
    `left`, `invitations` rows with `takeBack`, and seat
    `reopen`/`remove` actions), and `stop`.

### Links, sidebars, and Libretto node mapping

58. `link(scene, { title, description, params })` creates a
    read-only Libretto `link` part whose `to` is the target
    scene's resolved address
    ([`scenes.9`](#scene-declaration-and-addresses)).

59. `sidebar({ value, beside, after, narrow, current })` creates a
    Libretto `sidebar` part wrapping `value` with placement flags
    and optional active row id `current`.

60. Every container part serializes to a standard Libretto node
    according to this mapping:

| Container part | Serialized Libretto node |
| --- | --- |
| `null` or `undefined` | `value` of `null` |
| primitive (`string`, `boolean`, `number`) or `value(...)` | `value` (with optional `title`, `description`, `format`) |
| array of primitives or `list(...)` | `list` of primitive items |
| array of row objects or `list(...)` | `list` of `group` rows keyed by string `id` |
| plain object or `group(...)` | `group` of member nodes in key order |
| `action(...)` | `action` (or `group` of submit `action`s when `submits` is set) |
| live control (`text`, `number`, `flag`, `choice`, `choices`, `date`) | `field` with `value` and `set` action |
| `image(...)` | `image` (`description`, optional `title` and `src`) |
| `data(...)` | `data` (raw JSON value, `description`, optional `title`) |
| conversation handle or `conversation(...)` | `conversation` with `floor`, `approvals`, optional `voice`, `unread`, and sub-actions ([`scenes.51`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)) |
| `topic.approvals` or `conversation.approvals` | `list` of `approval` parts with `parts`, `changed`, and answer or reconciliation actions ([`scenes.54`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)) |
| `usePermissions()` | `list` of permission `group` rows ([`scenes.55`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)) |
| `useAdapters()` | `list` of external-service adapter `group` rows ([`scenes.56`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)) |
| `topic.sharing` | `group` of sharing controls, seats, and invitations, or `null` ([`scenes.57`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)) |
| `useActiveVoice()` | `group` of active voice state, fields, and actions ([`voice.23`](#voice-in-the-libretto-tree)), or `null` |
| `useProfile()` | `group` with `name`, `providers`, `spendingCap`, `spentUsd`, and `delete` ([`data.25`](#useprofile-and-useprofiles)) |
| `useProfiles()` | `group` with `list` rows (`current`, `open`, `remove`) and `add` ([`data.26`](#useprofile-and-useprofiles)) |
| `useInvitation()` | `group` with `actors`, `take`, and `decline` ([`together.29`](#joining-and-leaving)), or `null` |
| `useError()` | `group` with `code`, `sentence`, `address`, and context fields ([`scenes.72`](#the-error-scene)), or `null` |
| `link(...)` | `link` (`to`, `title`, `description`) |
| `sidebar(...)` | `sidebar` (`value`, `beside`, `after`, `narrow`, `current`) |

61. Drives address any action in a tree by the sequence of member
    keys and list row `id`s leading from the root `group` to that
    action.

### Navigation, middleware, and layout

62. Calling `useRouter()` returns `go(scene, params)` and `back()`
    (which navigates to the drive's previous scene address, or
    refuses with `app_refused` when no prior scene exists).

63. Calling `go` or `back` inside a press takes effect as `moved`
    once `run` succeeds, whereas calling `go` during container
    execution redirects immediately without recording the
    redirecting scene in `back` history.

64. When `src/middleware.ts` exists, its exported
    `middleware({ from, to })` runs on every navigation (with
    `from` omitted on initial entry), calling hooks like a
    container and returning nothing to allow, `{ scene, params }`
    to redirect, or `{ refuse: sentence }` to deny.

65. Middleware redirects chain up to at most 5 consecutive hops
    before failing into the error scene, while
    `{ refuse: sentence }` opens the error scene at the requested
    address with code `forbidden`
    ([`scenes.71`](#the-error-scene)).

66. When `src/layout.ts` exists, its default-exported container
    runs on every normal scene read with
    `{ scene: { id, params } }`, appending its returned parts
    after the open scene's own top-level keys (and refusing key
    collisions by naming both files).

67. Draft values typed into layout actions persist across scene
    navigations for the lifetime of the drive.

### The error scene

68. `errorScene` in `app.yaml` ([chapter 3](#3-the-app-file))
    optionally names a custom scene rendered whenever navigation
    or container execution fails
    ([`scenes.71`](#the-error-scene)).

69. When `app.yaml` omits `errorScene`, Vili uses a built-in error
    container returning `{ error: useError() }`.

70. A custom `errorScene` declares only `title` in `<id>.yaml`
    (with no `route`), cannot be targeted by `link` or `go`, and
    must include the part returned by `useError()` in its tree.

71. Vili renders the error scene at the requested or open address
    (skipping `src/layout.ts` and `src/middleware.ts`) in these
    cases:

| Failure condition | Code | Extra fields | Rule |
| --- | --- | --- | --- |
| address matches no declared route | `gone` | | [`scenes.13`](#route-matching) |
| navigation denied by `src/middleware.ts` | `forbidden` | | [`scenes.65`](#navigation-middleware-and-layout) |
| container, layout, or middleware throws, or redirects exceed 5 hops | thrown error code, or `app_failed` | `scene` (the failing scene id) | [`scenes.74`](#the-error-scene) |
| invitation token is not pending or cannot be claimed | `gone` | `status` (when known, [`together.19`](#invitations)) | [`together.16`](#invitations) |
| shared topic host runs a different build id | `build_differs` | | [`together.31`](#joining-and-leaving) |

72. Inside the error scene `useError()` returns a group part
    holding `code`, `sentence`, `address`, and any extra fields
    from [`scenes.71`](#the-error-scene), returning `null` in all
    other scenes.

73. A driver leaves the error scene by reading another address,
    following a link, or pressing `go` or `back`, without the
    error scene itself being added to `back` history.

74. Uncaught errors thrown while running a container, layout, or
    middleware open the error scene, whereas errors thrown inside
    an action's `run` refuse only that press
    ([`scenes.43`](#actions-and-live-controls)); if a custom
    `errorScene` itself throws, the drive's `read` is refused
    directly with the original code and sentence.

75. Every standalone build and `vili dev` server reserves
    `/_profile` (bypassing `src/middleware.ts`) for a built-in
    profile management scene returning
    `{ profile: useProfile(), adapters: useAdapters(), profiles: useProfiles() }`,
    allowing drivers in any browser or Libretto client to
    configure profiles, providers, service adapters,
    authentication, and spending caps without the `vili` CLI.

## 9. The SDK

Public entry points and exported symbols of `@viliai/vili` in
0.1.0, each governed by the chapter cited beside it. Its rules are
cited as `sdk.N`.

### Package entry points

1. Apps import Vili from a single package, `@viliai/vili`, which
   also ships the `vili` CLI.

2. `@viliai/vili` exposes exactly two package entry points in
   0.1.0, and importing any other subpath is refused by the build,
   naming it:

| Entry point | Exports |
| --- | --- |
| `@viliai/vili` | hooks, scene/form helpers, flow helpers, `fillPrivatePrompts`, and TypeScript types |
| `@viliai/vili/testing` | `startDrive`, `createClock`, `mockModelServer`, `toolCallReply`, and testing types ([chapter 13](#13-the-command-and-drives)) |

3. Every documented export in this chapter is always present
   regardless of which features a particular app uses.

### `@viliai/vili`: hooks

4. Containers, `src/layout.ts`, and `src/middleware.ts` read
   reactive state through these hooks:

| Hook | Returns | Chapter |
| --- | --- | --- |
| `useTopic` | handle to `root` or a child topic | 4 |
| `useCollection` | collection entries, metadata, and driver mutations | 4 |
| `useActors` | enabled actors in the database | 6 |
| `useModelVariant` | active model variant and `choose(name)` | 6 |
| `useRouter` | `go(scene, params)` and `back()` | 8 |
| `useClock` | `{ now() }` reading the drive's clock | 8 |
| `useError` | error details part inside the error scene, or `null` | 8 |
| `useSettings` | reactive app and general settings for the database | 12 |
| `useActiveVoice` | active host voice-mode part, or `null` | 11 |
| `usePermissions` | saved standing permissions list part for the profile | 7 |
| `useAdapters` | external-service adapters list part (`connected`, `connect`, `disconnect`) | 7 |
| `useProfile` | open profile part (`name`, `providers`, `spendingCap`, `spentUsd`, `delete`) | 12 |
| `useProfiles` | machine profiles part (`list` and `add`) | 12 |
| `useInvitation` | pending invitation part when joining, or `null` | 10 |

### `@viliai/vili`: scene and form helpers

5. Containers construct actions, live controls, and annotated
   Libretto nodes with these helpers:

| Helper | Constructs | Chapter |
| --- | --- | --- |
| `action` | pressable scene action wrapping a handler or operation | 8 |
| `text`, `number`, `flag`, `choice`, `choices`, `date` | action parameter refinement or standalone live `field` control | 8 |
| `link` | read-only navigation link to a scene | 8 |
| `sidebar` | persistent sidebar region around scene content | 8 |
| `image` | image node with required text `description` | 8 |
| `conversation` | conversation node with custom display or composer options | 8 |
| `value`, `group`, `list` | primitive, group, or list node with `title`, `description`, or `format` | 8 |
| `data` | raw JSON payload node with required `description` | 8 |

### `@viliai/vili`: flow helpers and types

6. Flow functions return `conversation.ask(...)` or one of these
   wait/termination helpers:

| Helper | Behavior | Chapter |
| --- | --- | --- |
| `close` | closes the conversation with an optional final message | 5 |
| `after` | waits for a span of time on the drive's clock | 5 |
| `approvalSettled` | waits until a pending or `'uncertain'` approval settles ([`conversations.36`](#waits)) | 5 |
| `signals` | waits for inter-conversation JSON signals | 5 |
| `presence` | waits for guest or seated-actor presence changes | 5 |

7. `@viliai/vili` exports these TypeScript types:

| Type | Represents | Chapter |
| --- | --- | --- |
| `TopicHandle`, `ConversationHandle` | topic and conversation handles | 4, 5 |
| `FlowContext`, `FlowWait` | flow step context argument and returned wait union | 5 |
| `Conversation`, `Prompts`, `Replies` | flow conversation view, prompt map, and ask reply list | 5 |
| `TopicContext`, `AppContext` | topic and app handles inside flows and operations | 4 |
| `ActorHandle`, `ActorGroup` | single actor and multi-actor ask group | 6 |
| `ActorPlay` | signature of `play` in `src/actors/<id>.code.ts` | 10 |
| `Seat`, `Invitation` | shared-topic seat and invitation objects | 10 |
| `OpContext`, `OpInput`, `AdapterClient` | operation execution context, inferred input, and `ctx.adapters.<name>` client | 7 |
| `Approval`, `OpCall`, `Adapters` | approval record, deferred `with(input)` call, and `useAdapters` return type | 7 |
| `Profile`, `Profiles` | return types of `useProfile` and `useProfiles` | 12 |
| `FromSchema`, `KeptJson` | JSON Schema type inference helper and serializable JSON value | 4 |
| `AppTypes` | project-specific generated declaration types | 2 |

### `@viliai/vili/testing`

8. `@viliai/vili/testing` exports programmatic driving and test
   utilities:

| Export | Purpose | Chapter |
| --- | --- | --- |
| `startDrive` | launches an app drive in Node and returns a standard Libretto `Drive` | 13 |
| `createClock` | creates a deterministic virtual clock for `startDrive` | 13 |
| `mockModelServer` | runs a local OpenAI Chat Completions HTTP/SSE server for scripted replies | 13 |
| `toolCallReply` | builds a scripted tool-call response for `mockModelServer` | 13 |
| `Drive`, `TestClock`, `MockModelServer`, `MockModelCall` | TypeScript interfaces for programmatic drives, clocks, and mock servers | 13 |

## 10. Together

Multi-participant topics across separate profiles: seats,
self-contained `vili1_...` invitation tokens, guest read/write
scoping and `mask.ts`, history policies, private messages and
sub-conversations, the lobby, model- and code-driven seated
actors, and encrypted room relay or same-machine transport. Its
rules are cited as `together.N`.

### Shared topics and seats

1. Setting `sharing.enabled: true` in `topic.yaml` enables
   inviting external drivers into topics of that kind, and
   requires the kind to declare `scene`
   ([`topics.6`](#topic-kind-declaration)) or be refused by the
   build.

2. `sharing` accepts only these keys, refusing any unknown key by
   name:

| Key | Value | Default when omitted |
| --- | --- | --- |
| `enabled` | `true` or `false`, whether human guests may be invited | `false` |
| `maxSeats` | integer from 1 to 6, total seats including the owner and seated actors | `3` |
| `onLeave` | `'reopen'`, `'remove'`, or `'driver'` ([`together.36`](#joining-and-leaving)) | `'reopen'` |
| `history` | `'choose'`, `'joining'`, or `'whole'` ([`together.45`](#pre-join-history-policies)) | `'choose'` |
| `write` | `'none'` or `'free'`, whether guest scenes may update shared fields ([`together.41`](#guest-readwrite-access-and-maskts)) | `'none'` |
| `ai` | actor group name whose actors may be placed into seats ([`together.63`](#seated-actors)) | none |

3. Every topic starts with a permanent `owner` seat occupied by
   its creator, which can never be removed
   ([`together.8`](#shared-topics-and-seats)).

4. Calling `topic.addSeats(labels)` appends one open seat per
   label (each matching `[A-Za-z][A-Za-z0-9_]{0,63}`, duplicates
   allowed) and returns the created `Seat` objects in order.

5. `topic.addSeats` may be called from the owner's scene, a flow,
   or an operation `run`, and is refused with `app_refused` in a
   guest's scene.

6. Total seats on a topic may not exceed `maxSeats`, and any
   `addSeats` call that would exceed `maxSeats` adds no seats and
   is refused with `app_refused`, naming both counts.

7. Each `Seat` object exposes `id`, `label`, `actor` (if occupied
   by an actor, [`together.63`](#seated-actors)), `member` (the
   occupying member, or `null` while open), `invitations`
   ([`together.18`](#invitations)), `left`
   ([`together.36`](#joining-and-leaving)), `reopen()`, and
   `remove()`.

8. Calling `seat.remove()` removes the seat, removes any occupant
   as `topic.remove(member)` does
   ([`together.35`](#joining-and-leaving)), and revokes any
   pending invitation left with no open seats
   ([`together.20`](#invitations)).

9. Removing a seat occupied by a human guest is permitted only in
   the owner's scene (while open or actor-occupied seats may also
   be removed in flows and operations), and removing the `owner`
   seat or calling `seat.remove()` from a guest's scene is refused
   with `app_refused`.

10. In the owner's scene `topic.sharing` returns a serializable
    sharing part
    ([`scenes.57`](#conversations-approvals-permissions-adapters-and-sharing-in-trees)),
    whereas in a guest's scene `topic.sharing` is `null`.

11. `topic.seats` in a scene (and `await topic.seats()` in a flow
    or operation) lists the topic's seats starting with `owner`
    followed by added seats in creation order.

12. `topic.role` equals `'owner'` or `'guest'` (with seated actors
    having `'guest'`), and `topic.members` (or
    `await topic.members()` in flows and operations) lists every
    member as `{ id, name, role, status, seat, away?, ai? }` with
    `status` equal to `'active'` or `'removed'`.

13. Each member's display `name` is the name a human guest entered
    when claiming an invitation, the owner's `name` live control
    on `topic.sharing` (1 to 100 characters, initialized to a Vili
    default), or a seated actor's `title`.

### Invitations

14. Calling `topic.inviteViaLink(seats, opts)` creates an
    invitation immediately from the owner's scene, a flow, or an
    operation `run`, and is refused with `app_refused` in a
    guest's scene or when `sharing.enabled` is not `true`.

15. `seats` must contain at least one seat of that topic with no
    duplicates (refused with `app_invalid` if empty, duplicated,
    or foreign), and every listed seat must currently be open
    (refused with `app_refused` otherwise).

16. `topic.inviteViaLink(seats, opts)` generates a self-contained
    `token` string prefixed with `vili1_` encoding the room id,
    end-to-end encryption key, and the `/rooms` WebSocket URL of
    the owner drive's selected `'rooms'` provider
    ([`together.83`](#provider-room-relay-and-presence)); opening
    a non-pending token renders the error scene with `gone` and
    the invitation's `status` ([`scenes.71`](#the-error-scene)).

17. Each `Invitation` object exposes `id`, `seats`, `token`,
    `taken` (`[{ seat, member, at }]`), `at`, `expiresAt` (or
    `null`), `status` ([`together.19`](#invitations)), and
    `takeBack()`.

18. One invitation may cover multiple open seats and one open seat
    may appear on multiple invitations, with each referenced seat
    listing the same `Invitation` object in `seat.invitations` as
    in `topic.invitations`.

19. An invitation starts as `'pending'` and transitions
    permanently to `'complete'` (all listed seats filled),
    `'expired'` (`expiresAt` elapsed while pending), or
    `'takenBack'`, and only a `'pending'` invitation can be
    claimed.

20. Calling `invitation.takeBack()` from the owner's scene, a
    flow, or an operation transitions a `'pending'` invitation to
    `'takenBack'` so its token admits no further guests, refusing
    non-pending invitations with `app_refused`.

21. `opts` optionally accepts `expiresIn` (a span of time per
    [`project.19`](#spans-of-time), refusing malformed spans or
    unknown keys with `app_invalid`), without which the invitation
    stays `'pending'` until completed, taken back, or sharing
    stops.

22. `topic.invitations` in the owner's scene (and
    `await topic.invitations()` in flows and operations) returns
    all invitations in creation order, while guest scenes read
    empty lists for both `topic.invitations` and
    `seat.invitations`.

23. Seat occupancy and invitation status update reactively in
    scenes and emit `presence` events to waiting flows
    ([`together.88`](#provider-room-relay-and-presence)).

24. Claiming a multi-seat invitation assigns the guest to the
    first currently open seat in the invitation's `seats` list.

### Joining and leaving

25. Claiming a pending invitation admits the guest immediately
    without a separate owner confirmation step, allowing the owner
    to remove the guest afterward if desired.

26. A drive started with `--join <token>`
    ([`command.15`](#vili-dev-vili-drive-and-vili-profile)) or
    `startDrive({ join })`
    ([`command.20`](#vili-test-and-programmatic-driving-viliaivilitesting))
    opens at `app.yaml`'s `invitationScene` on the drive's
    profile.

27. When `app.yaml` omits `invitationScene`, Vili renders a
    built-in invitation container returning
    `{ invitation: useInvitation() }`.

28. A custom `invitationScene` declares only `title` in
    `<id>.yaml` with no `route`, and cannot be targeted by `link`
    or `go`.

29. While a drive holds an unclaimed invitation token,
    `useInvitation()` returns a group part with these members (and
    returns `null` in all other drives or once claimed or
    declined):

| Member | Description |
| --- | --- |
| `actors` | list of seat labels currently occupied by actors (empty when none) |
| `take` | action accepting `{ name }` (1 to 100 characters) to claim the seat |
| `decline` | action abandoning the invitation and navigating to `/` |

30. Pressing `take` admits the drive's profile into the seat under
    `name` and navigates to the shared topic kind's `scene` with
    the topic's id ([`scenes.14`](#route-matching)).

31. A guest drive must match the owner host's build id
    ([`command.12`](#vili-new-and-vili-build)); if they differ,
    opening the shared topic renders the error scene with
    `build_differs` ([`scenes.71`](#the-error-scene)).

32. Membership is bound to the guest profile's database, so
    subsequent drives on that profile automatically reconnect as
    the same member.

33. Membership in a shared topic grants guest membership in all
    descendant topics below it, while seats exist only on the
    shared ancestor topic itself.

34. Calling `topic.leave()` in a guest's scene (including a seated
    actor's drive, [`together.68`](#seated-actors)) removes that
    guest from the topic and its descendants, whereas calling
    `leave()` as the owner or on an inherited child topic is
    refused with `app_refused`.

35. Calling `topic.remove(member)` removes a human guest or seated
    actor when called from the owner's scene, removes only seated
    actors when called from a flow or operation `run`, and is
    refused with `app_refused` in a guest's scene.

36. When a guest leaves or is removed, `sharing.onLeave` governs
    the vacated seat: `'reopen'` reopens it immediately,
    `'remove'` removes the seat
    ([`together.8`](#shared-topics-and-seats)), and `'driver'`
    holds it with `seat.left` set to that member until
    `seat.reopen()` or `seat.remove()` is called (refused with
    `app_refused` in a guest's scene).

37. A departed or removed member remains in `topic.members` with
    `status: 'removed'` and leaves all topic conversations,
    keeping their frozen local guest copy
    ([`data.24`](#topic-deletion-and-guest-local-copies)) while a
    removed actor's isolated profile and database are deleted
    ([`together.67`](#seated-actors)).

38. Pressing `stop` on `topic.sharing` revokes all pending
    invitations and removes all human guests while leaving seated
    actors in place.

39. When the owner deletes a shared topic, guest scenes read
    `topic.gone` with the deletion sentence.

### Guest read/write access and `mask.ts`

40. A guest's scenes read unmasked shared fields as-is and
    `shared: masked` fields through `mask.ts`, while each member's
    private (`shared: false`) fields remain exclusively in their
    own database.

41. `sharing.write` controls whether guest scenes may update
    shared fields: `'free'` allows updates under the same field
    approval rules as the owner, whereas `'none'` refuses guest
    shared field writes with `app_refused`.

42. A topic kind's folder must include `mask.ts` if and only if at
    least one field of that kind sets `shared: masked`, refusing
    mismatches at build time.

43. `mask.ts` exports a synchronous function
    `mask(fields, member)` — receiving persistent shared `fields`
    and `{ id, name, role, seat, conversations }` — and returns
    the masked field view for that member (hiding any field
    omitted from the returned object).

44. `mask` executes exclusively on the owner's host, transmitting
    only the masked result to each guest drive.

### Pre-join history policies

45. `sharing.history` determines what pre-join state a guest sees:
    `'joining'` exposes messages and shared revisions from the
    moment the guest joined onward, `'whole'` exposes full history
    from topic creation, and `'choose'` starts at `'joining'`
    until the owner switches it to `'whole'`.

46. Under `history: 'choose'`, `topic.sharing` exposes a `history`
    live control allowing the owner to upgrade visibility from
    `'joining'` to `'whole'` for all guests (never back).

47. Every conversation started after a guest joined is visible to
    that guest from its first message.

48. Beyond approvals requesting them or initiated by their press
    ([`ops.83`](#reading-approvals-in-code)), guests see approvals
    created after they joined, or all approvals when effective
    history is `'whole'`.

### Audience-restricted messages and sub-conversations

49. A message carrying `to` (a list of conversation members) is
    visible in scenes only to its author and the listed members
    (filtering the owner's scenes identically), while flows and
    operations read all messages.

50. `to` may be specified on member messages, flow
    `conversation.say(actor, ...)` messages, announcements, member
    asks (fixing the audience of all replies to that ask), and
    model asks.

51. Naming a non-member in `to` is refused with `app_invalid`;
    `to: []` is allowed only on a member's own message (making it
    visible solely to its writer and app code) and is refused with
    `app_invalid` elsewhere.

52. Every audience-restricted message carries `only` on its
    serialized Libretto message, naming its permitted recipients
    in words.

53. When building conversation history for a model ask, Vili
    includes only prior messages that every recipient of the ask's
    reply is allowed to read.

54. Passing `{ members }` to `start({ members })` starts a
    sub-conversation among a subset of topic members — from the
    owner's scene (always including the owner) or from a flow with
    the listed members.

55. Only flows and current or former members of a sub-conversation
    may access it; any other member (including an excluded owner)
    is refused with `outside_scope`.

56. Flows add or remove participants via
    `conversation.members.add(member, { history })` (`'joining'`
    by default, or `'whole'`) and
    `conversation.members.remove(member)`, and members may leave
    from a scene via `conversation.leave()`, retaining read-only
    access to messages seen before leaving.

### Per-member unread state and muting

57. Each member's database tracks `conversation.unread` and
    `conversation.markRead()` independently, refusing `markRead`
    calls from flows or operations.

58. `conversation.mute(member)` and `conversation.unmute(member)`
    store per-member mute state in that member's database, hiding
    muted speakers from that member's scenes and `unread` count
    while flows and models still read their messages.

### The lobby

59. Every topic of a kind with `sharing.enabled: true` provides a
    built-in **lobby** conversation (`topic.lobby` in scenes,
    absent in flows, operations, and unshared child topics,
    [`conversations.2`](#conversation-kind-files)).

60. A lobby has no flow or turn floor: any active member may send
    a text-only message of 1 to 2,000 characters at any time
    (starting the lobby on the first message), while `data` or
    explicit `to` on a lobby message is refused with
    `app_invalid`.

61. Leading `@Name` tokens on a lobby message match active members
    case-insensitively by space-stripped full name first and
    unique prefix second, restricting visibility to the mentioned
    members and writer (with `only` set, and refusing with
    `app_invalid` if any mention matches zero or multiple
    members).

62. Only `say`, `markRead`, `mute`, and `unmute` are permitted on
    a lobby (all other conversation actions refusing with
    `app_refused`), and no flow or model ask ever reads lobby
    messages.

### Seated actors

63. Calling `topic.seatActors(seats, actors)` from the owner's
    scene, a flow, or an operation `run` places each actor id in
    `actors` (from the kind's `sharing.ai` group) into the open
    seat at the matching index of `seats`.

64. Each seated actor immediately becomes an active `'guest'`
    member with `ai: true` and its `title` as `name`, requires no
    invitation, and remains seated if human sharing stops
    ([`together.38`](#joining-and-leaving)).

65. `topic.seatActors` is refused with `app_invalid` when `seats`
    and `actors` differ in length, and with `app_refused` when
    called from a guest's scene or when any target seat is not
    open.

66. A topic kind declaring `sharing.ai` must specify `scene`
    ([`topics.6`](#topic-kind-declaration)) and need not set
    `sharing.enabled: true`.

67. Vili runs each seated actor as an isolated headless drive
    ([`command.30`](#libretto-protocol-behavior)) on a dedicated
    profile created beside the owner's database on the owner's
    host, deleting that profile and database when the actor leaves
    or is removed, or when the topic or owner database is deleted.

68. The seated actor's drive opens the topic kind's `scene` under
    the exact same visibility, `mask.ts`, and history rules as a
    human guest
    ([`together.40`](#guest-readwrite-access-and-maskts),
    [`together.45`](#pre-join-history-policies)), with every
    action it triggers executing as a press by that member.

69. When woken, a seated actor **plays**: if
    `src/actors/<id>.code.ts` exists, execution always begins in
    `play`
    ([`together.76`](#seated-actors-with-custom-play-code));
    otherwise Vili runs one automatic model turn
    ([`together.70`](#seated-actors)).

70. On an automatic model turn, Vili prepends a system disclosure
    stating that the model is an AI member acting through scene
    tools, exposes every enabled scene action plus an
    address-navigation tool, and routes the call through the
    owner's ordered profile providers and spending cap
    ([`actors.19`](#routing-through-ordered-profile-providers)).

71. Five events wake a seated actor: a new readable message from
    another speaker, an open member ask naming the actor, a
    pending approval requesting the actor
    ([`ops.43`](#approval-policies-and-implied-consent)),
    `topic.wake(member, note)` from a flow or owner operation
    (`note` at most 4,000 characters, refused with `app_refused`
    on non-actors), and the actor's `every` timer
    ([`actors.2`](#actor-files-and-definition-modes)).

72. A seated actor never runs two plays concurrently nor starts a
    new play within 2 seconds of its previous play, coalescing
    wakes that arrive mid-play into a single follow-up play
    carrying all accumulated wake notes.

73. Every model-driven seated actor has a private built-in
    `thinking` conversation (`topic.thinking(member)` in flows and
    operations, hidden from scenes unless a flow adds a member via
    [`together.56`](#audience-restricted-messages-and-sub-conversations))
    recording the latest scene snapshot and the actor's prior
    outputs and presses.

74. A seated actor is marked `away` after a failed model turn or
    `play` execution until a subsequent play succeeds.

### Seated actors with custom `play` code

75. Placing `src/actors/<id>.code.ts` (or `.js`) beside
    `src/actors/<id>.md` defines a code-driven actor; the file
    must export `play` and nothing else, refusing extra exports by
    name.

76. Whenever a seated actor with `<id>.code.ts` wakes
    ([`together.71`](#seated-actors),
    [`together.72`](#seated-actors)), Vili invokes `play` on the
    owner's host instead of running an automatic model turn.

77. `play` receives `{ address, scene, notes, woke, ask, open }`,
    where `scene` materializes the seat's current Libretto tree
    with callable action functions, `notes` holds the JSON
    returned by the previous `play` (`null` initially), and `woke`
    lists all wake notes received since the last play.

78. Calling `open(address)` inside `play` re-reads the seat's
    scene after a navigation press, refusing if the seat is not at
    `address`.

79. Calling `ask(question, { tools, endWith })` inside `play`
    invokes the actor's configured `model` (reading its `persona`
    if declared, routed through the owner's ordered profile
    providers and spending cap, with `endWith` returning at most
    256 KiB of JSON), and is refused if the actor declared no
    `model`.

80. If the host stops mid-`play`, Vili replays `play` from its
    start on recovery and deduplicates already-recorded reads,
    presses, and `ask` calls
    ([`conversations.27`](#flow-functions-and-strands)), refusing
    if replay diverges.

81. The JSON value returned by `play` (at most 1 MiB) is saved
    privately as `notes` in the actor's isolated database for its
    next `play`, unreadable by scenes, flows, or operations.

82. If `play` throws, returns non-JSON or notes exceeding 1 MiB,
    or runs longer than 15 minutes, the play fails — keeping prior
    presses and previous `notes` intact and marking the actor
    `away` ([`together.74`](#seated-actors)).

### Provider room relay and presence

83. When hosting a shared topic, Vili selects the first enabled,
    authenticated provider in the owner drive's ordered
    `providers` list whose `enabledCapabilities` includes
    `'rooms'` (falling back in Node drives to Vili's in-process
    `127.0.0.1` `vili serve` provider,
    [`command.27`](#vilis-built-in-provider-server-vili-serve),
    and refusing with `app_refused` in `dist/web/` browser drives
    if no `'rooms'` provider is enabled) and opens `/rooms` over
    WebSocket (`ws://` or `wss://`, sending
    `Authorization: Bearer` when authenticated).

84. Each guest drive claiming or reopening a `vili1_...`
    invitation connects directly to the `/rooms` WebSocket URL
    encoded inside that token — authorized by the invitation token
    itself without needing credentials on the owner's provider —
    regardless of which providers the guest's own profile
    configures.

85. A provider's `/rooms` relay exchanges frames encrypted end to
    end with the invitation token's key, never receives the
    encryption key, reads no topic content, and stores no room
    state on disk.

86. The owner's host holds the authoritative shared topic and
    executes all flows, operations, `check` handlers, `mask`,
    model calls, speech calls, and seated actors, while guest
    drives run containers locally over masked state and forward
    presses and writes over the encrypted channel.

87. A human guest is marked `away` when the owner's host hears no
    frame or heartbeat from their drive for 2.5 seconds (clearing
    on the next frame), feeding `presence` waits
    ([`conversations.40`](#waits)) and `skipPolicy.away`
    ([`conversations.32`](#waits)).

88. A guest's initial arrival in a topic delivers
    `{ member, present: true, at }` to any active `presence` wait.

89. A guest drive considers the host away after 5 seconds without
    contact from the owner's host: the owner shows as `away`,
    guest scenes read their cached local copy
    ([`data.22`](#topic-deletion-and-guest-local-copies)), writes
    to the guest's private (`shared: false`) fields still succeed
    locally, and every other press or write is refused with
    `host_away`.

## 11. Voice

Speech capabilities routed through profile providers, actor
voices, local-host conversation voice mode exposed over Libretto,
`<spoken>` narration, local audio caching, and read-aloud
playback. Its rules are cited as `voice.N`.

### Speech routing through ordered profile providers

1. All speech calls in an app — batch transcription (`hear`), live
   streaming transcription (`listen`), and speech synthesis
   (`speak`) — execute as model calls routed through the ordered
   `providers` list on the topic owner's profile
   ([`actors.24`](#routing-through-ordered-profile-providers),
   [`actors.25`](#routing-through-ordered-profile-providers)).

2. `hear` sends 16 kHz mono WAV audio to the first enabled
   provider delivering `'hear'` and resolves to
   `{ text, model, costUsd? }`.

3. When an enabled provider delivers `'listen'`, voice mode
   streams live 16-bit little-endian mono PCM audio to that
   provider and receives incremental transcripts, turn-end events,
   `model`, and optional `costUsd`, falling back to segmented
   `hear` turns when only `'hear'` is delivered.

4. `speak` sends up to 1,000 characters of text (plus optional
   `voice`, [`voice.10`](#actor-voices)) to the first enabled
   provider delivering `'speak'` and resolves to
   `{ audio, mediaType, sampleRate?, model, costUsd? }` in 16-bit
   mono `audio/pcm` or `audio/mpeg`, `audio/ogg`, or `audio/wav`.

5. Starting voice mode when no enabled provider on the owner's
   profile delivers `'listen'` or `'hear'`, or starting read-aloud
   when no enabled provider delivers `'speak'`, is refused with
   `voice_unavailable`.

6. Speech calls share the owner profile's `spendingCap`
   enforcement
   ([`actors.29`](#routing-through-ordered-profile-providers)),
   failing with `call_unpaid` without a network request whenever
   `spendingCap === 0` or `spentUsd >= spendingCap`.

7. Vili passes `voiceLanguage` to `hear`/`listen` and
   `replyLanguage` to `speak` from the database's general settings
   ([`data.19`](#settings)).

8. Speech API calls execute on the topic owner's host; in shared
   topics, guest drives capture and play audio locally while
   relaying recordings and synthesized audio through the owner's
   host.

9. Every speech call's reported `costUsd` (or `0` when unreported)
   adds to the owner profile's spend
   ([`data.10`](#profiles-and-device-local-storage)) and records
   an entry of kind `'hear'` or `'speak'` with its `model` in
   conversation and topic `usage`
   ([`actors.44`](#usage-and-cost-accounting)).

### Actor voices

10. An actor's `voice`
    ([`actors.2`](#actor-files-and-definition-modes)) is a string
    of 1 to 200 characters passed verbatim to `speak`, while
    actors without `voice` and announcements omit `voice` so the
    speech service uses its default voice.

### Local-host conversation voice mode

11. In `<name>.conversation.md`
    ([`conversations.4`](#conversation-kind-files)), `voice`
    enables voice mode when set to `true` or an options object
    with these keys (refusing unknown keys by name), and disables
    it when omitted or `false`:

| Key | Value | Default when omitted |
| --- | --- | --- |
| `pause` | trailing silence ending a spoken turn under `hear`, a span ([`project.19`](#spans-of-time)) from `'1s'` to `'5s'` | `'2s'` |
| `silence` | idle duration ending voice mode ([`voice.19`](#local-host-conversation-voice-mode)): a span of at most `'1h'`, `'never'`, or the name of an `integer` app setting in seconds (`0` for never) | `'30s'` |
| `talkOver` | `true` lets driver speech interrupt finished reply playback in single-member conversations | `false` |
| `narration` | `true` instructs models that replies may be spoken aloud ([`voice.28`](#spoken-message-text-spoken-narration-and-read-aloud)) | `false` |

12. **Voice mode** runs a live spoken session on one conversation
    in which recognized driver speech is submitted as member
    messages and actor replies are spoken aloud as they stream.

13. Voice mode captures microphone audio and plays synthesized
    replies locally on the drive's host — inside the Node process
    on desktop/CLI or via Web Audio in `dist/web/` — allowing at
    most one active voice mode per host instance across scenes and
    ending with `state: 'off'` and an explanatory `line` if audio
    access is unavailable.

14. Calling `conversation.startVoice({ speed })` in a scene or
    pressing `start` on the conversation's `voice` tree part
    starts voice mode immediately (stopping any active
    read-aloud), refusing with `voice_unavailable` if the kind
    disables `voice` or `app_refused` from flows and operations.

15. A driver's spoken turn ends when `listen` detects turn end (or
    after `voice.pause` of silence under `hear`), after 120
    seconds of continuous speech, or when `tap` is pressed,
    submitting the recognized text via `conversation.say`
    ([`conversations.75`](#conversation-handle-inside-a-scene)).

16. While the conversation has no open turn for the member
    ([`conversations.30`](#waits)), voice mode pauses capture in
    `state: 'waiting'` and flushes any captured turn once a turn
    opens.

17. As an actor reply streams, Vili synthesizes and plays it
    sentence by sentence in `state: 'speaking'` (pausing mic
    capture unless `voice.talkOver` applies in a single-member
    conversation), and pressing `tap` during playback cuts the
    remainder of that reply.

18. In a single-member conversation, speaking while a reply is
    still streaming before audio playback starts cancels that
    reply like `conversation.cancel()` and appends the new
    utterance, while setting `muted` to `true` suspends mic
    capture until unmuted or `tap`.

19. Voice mode ends after `voice.silence` of idle silence with no
    speech or reply activity (clamping integer settings to 0 to
    3,600 seconds), exposing a `warning` countdown during the
    final 10 seconds that `stay` resets.

20. Voice mode also ends on `leave`, when another voice mode
    starts, when the conversation or drive closes, or when a
    speech call or audio device fails (leaving `state: 'off'`, any
    unsent transcript in `unsent`, and any error sentence in
    `line`).

21. In shared conversations, audience-restricted (`to`) messages
    play only on permitted recipients' hosts, and Vili announces
    the new speaker's name whenever the speaker changes between
    spoken messages.

### Voice in the Libretto tree

22. Every conversation whose kind enables `voice` includes a
    `voice` group on its Libretto `conversation` part, and
    `useActiveVoice()` returns that same group while voice mode is
    active on the host (or `null` otherwise).

23. A `voice` group exposes these state values, live `field`
    controls, and currently usable actions:

| Member | Description |
| --- | --- |
| `conversation` | id of the conversation |
| `state` | `'off'`, `'listening'`, `'hearing'`, `'thinking'`, `'speaking'`, `'waiting'`, or `'muted'` |
| `heard` | live transcript of the current spoken turn |
| `unsent`, `line` | unsent transcript and failure explanation from the last ended session |
| `warning` | remaining seconds during the final 10 seconds before idle timeout |
| `muted` | boolean live `field` control toggling microphone mute |
| `speed` | numeric live `field` control for playback speed ([`voice.24`](#voice-in-the-libretto-tree)) |
| `start`, `tap`, `stay`, `leave` | actions exposed whenever valid in the current `state` |

24. Playback `speed` accepts `0.75`, `1` (the default), `1.25`,
    `1.5`, or `2`, refusing any other value with `app_invalid`.

### Spoken message text, `<spoken>` narration, and read-aloud

25. Vili speaks actor messages and announcements that supply
    `spoken` (stripping Markdown syntax and summarizing code
    blocks or tables as a single short sentence), and never speaks
    human messages or `'failed'`/`'cut'` replies.

26. `conversation.say(actor, text, { spoken })`,
    `conversation.publish(reply, { spoken })`, and
    `conversation.announce(text, { spoken })` override spoken
    text, whereas `{ voice: false }` on `say` or `publish`
    suppresses speech (and combining `spoken` with `voice: false`
    is refused).

27. Passing `voice: false` on a model ask suppresses speech
    playback for that ask's reply.

28. When `voice.narration` is active, asks whose replies may be
    spoken append the kind's `narration` prompt (or Vili's
    built-in narration prompt) instructing the model that it may
    open its reply with `<spoken>…</spoken>`, which Vili strips
    from visible `text` and speaks immediately upon `</spoken>`.

29. Setting `narration` (`true` or `false`) on an individual ask
    overrides the kind's `voice.narration`, while `voice: false`
    omits the narration prompt.

30. Completed synthesized audio is cached inside the database
    folder up to `voiceKept` MB ([`data.19`](#settings)), evicting
    least-recently-used topics whole so replaying unchanged actor
    voices makes no duplicate speech calls.

31. Calling `topic.readAloud(text, { as, speed })` in a scene
    synthesizes and plays up to 65,536 characters on the local
    host using actor `as` (or default voice when omitted).

32. Calling `conversation.readAloud({ from, speed })` in a scene
    (or pressing `readAloud` / `stopReading` on the Libretto
    `conversation` part when an enabled provider delivers
    `'speak'` and voice mode is `'off'`) reads spoken replies
    sequentially from `from` (or the start), refusing with
    `voice_mode_on` while voice mode is active.

33. Both `readAloud` methods return
    `{ state, spoken, message, stop(), pause(on), done }` (`state`
    among `'starting'`, `'speaking'`, `'waiting'`, `'paused'`,
    `'stopped'`), allowing one active read-aloud per host process.

## 12. Profiles and data

Device-local storage in `VILI_DATA` and browser `IndexedDB`,
ordered profile providers and authentication, spending caps,
isolated app databases, permanent revisions, app and general
settings, topic deletion, guest local copies, and profile hooks.
Its rules are cited as `data.N`.

### Profiles and device-local storage

1. Vili keeps all profile and app state strictly on the driver's
   own device, never inside an app project or on an app host: Node
   drives store profiles under `VILI_DATA` (defaulting to
   `~/.vili`) at `profiles/<profile>/apps/<id>/`, and static web
   builds (`dist/web/`) store the same isolated profile and
   database structure in the browser origin's `IndexedDB`
   ([`appfile.1`](#keys)).

2. Internal storage formats in `VILI_DATA` and `IndexedDB` belong
   to Vili; app code accesses state solely through handles and
   hooks and never receives filesystem paths or raw credentials.

3. Every profile name starts with an ASCII letter or digit
   followed by at most 63 ASCII letters, digits, `_`, or `-`;
   opening an app without specifying `--profile` reopens the
   profile last used for that app, or creates and opens `main` on
   first run.

4. A newly created profile starts with zero user-added providers,
   `spendingCap: null`, and `spentUsd: 0`, guaranteeing that an
   unconnected profile makes no paid calls and spends `0` dollars.

5. Each profile stores one ordered priority list of `providers`
   ([`actors.24`](#routing-through-ordered-profile-providers)),
   placing user-added entries ahead of Vili's automatic Node
   `local` rooms fallback (and surfacing any unadded `app.yaml`
   `privatePrompts` URLs in `useProfile()` for quick sign-in),
   managed via `vili profile` or `useProfile()`
   ([`data.25`](#useprofile-and-useprofiles)) without ever
   exposing secret credentials.

6. Every entry in a profile's `providers` list supports three
   authentication modes — `'none'` (unauthenticated), `'key'` (an
   API key or bearer token), and `'oauth'` (interactive OAuth
   sign-in) — keeping all keys and OAuth tokens strictly inside
   local profile storage and never exposing them in `useProfile()`
   or Libretto trees.

7. OAuth sign-in is supported on the `openrouter` preset
   (exchanging an `S256` PKCE loopback callback for a
   profile-stored key) and on any `custom` provider whose
   `GET /.well-known/vili` manifest declares `auth` OAuth
   endpoints
   ([`command.26`](#vilis-built-in-provider-server-vili-serve)).

8. Against a manifest's OAuth endpoints, Vili runs OAuth 2.0
   Authorization Code with `S256` PKCE over an ephemeral local
   loopback callback by default, or OAuth 2.0 Device Authorization
   Grant (`RFC 8628`) when `--device` is requested or no local
   loopback is used.

9. When an `'oauth'` credential holds a `refreshToken`, Vili
   automatically refreshes `accessToken` at the manifest's `token`
   endpoint before expiry or once upon HTTP `401` (marking the
   entry's auth `state` as `'signed_out'` if refresh is rejected),
   and signing out calls `revoke` when declared and deletes the
   stored credential from the profile.

10. A profile's `spendingCap` is either `null` (uncapped) or a
    dollar amount `>= 0` (`0` blocking all networked model and
    speech calls), and `spentUsd` accumulates recorded call costs
    across apps on that profile, refusing new calls with
    `call_unpaid` whenever `spendingCap === 0` or
    `spentUsd >= spendingCap`.

### Database contents and size limits

11. A topic's persistent shared fields, revisions, persistent
    conversations, and approvals live in the owner's app database,
    private (`shared: false`) fields live in each member's own app
    database, and `keep: false` fields or conversations exist in
    memory only.

12. Alongside topics, an app database stores custom collection
    entries and disabled flags, the selected model variant, app
    and general settings, standing `always` permissions, adapter
    credentials
    ([`ops.14`](#adapters-and-external-service-authentication)),
    in-flight adapter write journals
    ([`ops.24`](#adapter-reads-writes-and-reconciliation)), cached
    voice audio, usage logs, and guest copies of shared topics
    ([`data.22`](#topic-deletion-and-guest-local-copies)).

13. A topic's persistent fields (shared fields combined, or one
    member's private fields combined) may total at most 4 MiB of
    JSON and a single write at most 2 MiB (refusing larger
    payloads with `app_invalid`), with no cap on topic count per
    database.

### Revision persistence

14. All recorded revisions of a topic's persistent fields are
    retained for the lifetime of the topic, and restoring prior
    state is performed by reading an earlier revision
    ([`topics.40`](#revisions)) and writing its values forward.

15. `topic.update(change, { title })` and
    `topic.checkpoint({ title })` attach an optional title of at
    most 1,000 characters to the resulting revision.

16. Entries in `topic.history` contain `revision`, `at`, `title`,
    `line` (`'shared'` or `'own'`), `fields` (modified field
    names), and optional `by` and `approval`, refusing with
    `app_refused` any write that attempts to forge `by`.

### Settings

17. `settings.yaml` declares at most 100 app settings keyed by
    `[a-z][a-z0-9_]{0,40}`, each specifying a type below or
    `{ type, default, title, description }` (`title` at most 120
    characters, `description` at most 600 characters), refusing
    unknown keys by name:

| Type | Value shape | Default when `default` is omitted |
| --- | --- | --- |
| `string` | string | `''` |
| `number`, `integer` | finite number or integer | `0` |
| `boolean` | `true` or `false` | `false` |
| `time` | `HH:MM` wall-clock time | `'09:00'` |
| `days` | list of unique day codes (`mon` to `sun`) | all seven days |

18. Calling `useSettings()` in a container returns reactive `app`
    values, `set(name, value)` (refusing invalid types with
    `app_invalid`, naming the setting), reactive `general` values,
    and `setGeneral(name, value)`, while flows and operations read
    the owner's snapshot as `settings`.

19. `general` provides these Vili-managed per-app settings:

| Setting | Controls | Default until set |
| --- | --- | --- |
| `replyLanguage` | target language for model replies ([`actors.22`](#routing-through-ordered-profile-providers)) and `speak` ([`voice.7`](#speech-routing-through-ordered-profile-providers)) | profile default, or `app.yaml`'s `language` |
| `voiceLanguage` | spoken input language for `hear` and `listen` ([`voice.7`](#speech-routing-through-ordered-profile-providers)) | profile default, or `app.yaml`'s `language` |
| `voiceKept` | maximum cached synthesized audio for this app in MB, from 0 to 100,000 ([`voice.30`](#spoken-message-text-spoken-narration-and-read-aloud)) | `200` |

20. In 0.1.0 Vili formats its own runtime and refusal sentences in
    English, substituting each topic kind's `noun`
    ([`topics.7`](#topic-kind-declaration)).

### Topic deletion and guest local copies

21. Only the topic owner may call `topic.delete()` (from the
    owner's scene or a flow/operation on an owner turn, refusing
    with `app_refused` on guest turns or on `root`), deleting the
    topic, its descendants, fields, revisions, conversations,
    approvals, seats, invitations, cached audio, and seated-actor
    profiles without confirmation while preserving historical
    `usage` cost records.

22. A guest's database maintains a local **copy** of the latest
    masked state received from the owner's host alongside the
    guest's private (`shared: false`) fields.

23. While the owner's host is unreachable
    ([`together.89`](#provider-room-relay-and-presence)), guest
    scenes read from that cached copy, private field writes still
    succeed locally, and any uncached read or shared press/write
    is refused with `host_away`.

24. If the owner removes the guest, stops sharing, or deletes the
    topic, the guest's local copy remains readable and frozen in
    the guest's database until the guest calls `topic.leave()`,
    which deletes the copy.

### `useProfile` and `useProfiles`

25. Calling `useProfile()` returns a group part
    ([`scenes.60`](#links-sidebars-and-libretto-node-mapping))
    representing the drive's active profile:

| Member | Description |
| --- | --- |
| `name` | profile name |
| `providers` | `group` with `list` (ordered rows `{ id, preset, source, address, capabilities, enabledCapabilities, models, enabled, auth }`, each with `enabled` and per-capability toggles, non-secret `auth` status and `{ setKey?, signIn?, signOut? }` actions per [`data.6`](#profiles-and-device-local-storage), and `remove` on `'profile'` rows), `add` action, and `reorder` action accepting `{ ids }` |
| `spendingCap` | live `field` control accepting a dollar amount `>= 0` or `null` |
| `spentUsd` | cumulative dollar spend recorded on this profile across apps |
| `delete` | `action` (`effect: 'destroy'`) wiping this app's database on the profile and reinitializing `root` |

26. Calling `useProfiles()` returns a group part listing all
    profiles in the host's local storage (`VILI_DATA` or browser
    `IndexedDB`): `list` (rows keyed by profile name with
    `current`, `open` action to switch this drive's profile, and
    `remove` destroy action refused with `app_refused` if any
    drive is open on that profile) and `add` (action taking
    `{ name }`, refused with `app_invalid` on malformed or
    duplicate names).

## 13. The command and drives

The `vili` authoring CLI, standalone `dist/app.mjs` and
`dist/web/` builds, programmatic driving and testing utilities
(`startDrive`, `createClock`, `mockModelServer`), `vili serve`,
and Vili's Libretto protocol behavior. Its rules are cited as
`command.N`.

### The `vili` CLI

1. `@viliai/vili` provides the `vili` authoring and
   provider-server executable ([`sdk.1`](#package-entry-points),
   delegating to a project's locally installed `@viliai/vili`
   inside a project), while compiled apps run standalone with no
   `vili` CLI required ([`command.11`](#vili-new-and-vili-build)).

2. `vili` provides these subcommands and rejects unrecognized
   commands with exit code `2` and usage text:

| Command | Purpose |
| --- | --- |
| `vili new <folder>` | scaffolds a minimal 0.1.0 project ([`command.6`](#vili-new-and-vili-build)) |
| `vili build [<folder>]` | validates and compiles standalone `dist/app.mjs`, `dist/web/`, and optional `dist/prompts.json` ([`command.7`](#vili-new-and-vili-build)) |
| `vili dev [<folder>]` | watches sources, rebuilds on save, serves Libretto and `@viliai/libretto/web` locally, and runs a local `'rooms'` provider ([`command.13`](#vili-dev-vili-drive-and-vili-profile)) |
| `vili drive [<folder>]` | serves one stdio Libretto drive (`messages` or `--mcp`) for a project ([`command.14`](#vili-dev-vili-drive-and-vili-profile)) |
| `vili profile <action>…` | manages `VILI_DATA` profiles, ordered providers, authentication, and spending caps ([`command.17`](#vili-dev-vili-drive-and-vili-profile)) |
| `vili test [<folder>]` | builds, smoke-opens `/`, and runs Vitest suites ([`command.18`](#vili-test-and-programmatic-driving-viliaivilitesting)) |
| `vili serve` | runs Vili's provider server hosting `/.well-known/vili`, `/rooms`, and optional `--prompts` `/v1` chat ([`command.27`](#vilis-built-in-provider-server-vili-serve)) |

3. `<folder>` defaults to the current working directory.

4. No `vili` subcommand blocks on interactive disclaimers or
   startup prompts.

5. Every subcommand supports `--help`, `--json` (one JSON event
   per line), and `--verbose`, exiting `0` on success, `1` on
   build/runtime/test failure, and `2` on invalid CLI flags.

### `vili new` and `vili build`

6. `vili new <folder>` creates `app.yaml`, `package.json` (pinning
   `@viliai/vili` to the CLI's exact version),
   `src/topics/topic.yaml`, `src/scenes/home.yaml`, and
   `src/scenes/home.ts` inside an empty or new directory, refusing
   non-empty directories.

7. `vili build` validates all declarations and modules read by
   [chapter 2](#2-an-apps-project) ([`project.2`](#the-root)) plus
   installed `package.json` dependencies, generates
   `.vili.types.ts`, and emits standalone build artifacts into
   `dist/` ([`project.4`](#the-root),
   [`command.9`](#vili-new-and-vili-build)), skipping work when
   inputs are unchanged.

8. During compilation `vili build` loads flow and operation
   modules once in Node to inspect their exports, and on any build
   refusal reports the offending file (and key or line when known)
   without overwriting existing files in `dist/`.

9. `vili build` always writes `dist/app.mjs` (a deterministic,
   self-contained Node ES module bundling the app, Vili's runtime,
   and Libretto's server and web presenter) and, when `app.yaml`
   declares `privatePrompts`, writes `dist/prompts.json` beside it
   ([`actors.32`](#private-prompts)).

10. Whenever `src/` imports no Node-only built-ins, `vili build`
    also writes `dist/web/` (`index.html` and static assets
    bundling the app, Vili's browser runtime over `IndexedDB`, and
    `@viliai/libretto/web`, never containing `prompts.json`);
    passing `--web` requires `dist/web/` and refuses Node-only
    imports by file and specifier.

11. Running `node dist/app.mjs` requires no `vili` CLI: by default
    (`--port <n>`, `--host <addr>` defaulting to `127.0.0.1`,
    optional `--key` or `--key-env`) it serves Libretto over HTTP
    plus `@viliai/libretto/web` at `/`, under `--stdio` or `--mcp`
    it serves one stdio Libretto drive, and under
    `profile <action>…` it runs
    [`command.17`](#vili-dev-vili-drive-and-vili-profile).

12. Every compiled `dist/app.mjs` and `dist/web/` bundle embeds
    the same deterministic **build id** derived from the app's
    canonical build inputs and Vili's version
    ([`limits.19`](#versions-and-series)), verified when guests
    join shared topics across Node and browser drives
    ([`together.31`](#joining-and-leaving)).

### `vili dev`, `vili drive`, and `vili profile`

13. `vili dev` compiles the project, watches `app.yaml`,
    `settings.yaml`, and `src/` to hot-rebuild on save (keeping
    the last valid build live when a rebuild fails and filling any
    `privatePrompts` locally from `src/`), provides an in-process
    local `'rooms'` provider
    ([`command.27`](#vilis-built-in-provider-server-vili-serve))
    when needed, and serves Libretto plus `@viliai/libretto/web`
    on `127.0.0.1` (`--port <n>` and `--profile <name>`).

14. `vili drive` opens one headless drive over standard input and
    output using Libretto's newline-delimited JSON `messages`
    binding by default or Libretto's `mcp` binding under `--mcp`,
    closing cleanly when standard input closes.

15. `vili drive` accepts `--profile <name>`
    ([`data.3`](#profiles-and-device-local-storage)) and
    `--join <token>` ([`together.26`](#joining-and-leaving)),
    sharing live database state with `vili dev` or other
    concurrent `vili drive` processes on the same profile.

16. Application `console` output, model/speech call summaries, and
    refusals during `vili drive` or `vili dev` append to
    `.vili/dev.log` so `vili drive`'s standard output carries pure
    Libretto protocol traffic.

17. `vili profile` manages profiles in `VILI_DATA` via these
    subcommands:

| Subcommand | Action |
| --- | --- |
| `vili profile list` | lists profiles with `spendingCap`, `spentUsd`, and provider counts |
| `vili profile create <name>` | creates a fresh profile ([`data.4`](#profiles-and-device-local-storage)) |
| `vili profile show [<name>]` | displays ordered providers (with capabilities and auth state) and spend, redacting all secrets |
| `vili profile delete <name>` | deletes the profile and all app databases under it |
| `vili profile add <name> <preset-or-url> …` | adds a provider (`<preset>` or `http(s)://` URL per [`actors.24`](#routing-through-ordered-profile-providers), authenticating with `--key`, `--key-env`, or `--oauth` (`--device`), plus `--models`, `--hears`, `--speaks`) |
| `vili profile remove <name> <id>` | removes user-added provider `<id>` from the profile |
| `vili profile enable <name> <id>` / `disable <name> <id>` | enables or disables provider `<id>` (or one capability via `--capability <name>`) |
| `vili profile reorder <name> <id>…` | sets the priority order of the profile's providers |
| `vili profile login <name> <id> [--device]` | runs OAuth sign-in for provider `<id>` ([`data.8`](#profiles-and-device-local-storage)) |
| `vili profile logout <name> <id>` | signs out and removes stored credentials for provider `<id>` ([`data.9`](#profiles-and-device-local-storage)) |
| `vili profile cap <name> <usd\|none>` | sets `spendingCap` in dollars or clears it to `null` |
| `vili profile reset-spend <name>` | resets `spentUsd` to `0` |

### `vili test` and programmatic driving (`@viliai/vili/testing`)

18. `vili test` compiles the project, verifies that `/` renders
    cleanly on a fresh unconnected profile with `0` model calls,
    and executes `<name>.test.ts` (or `.js`) files under `test/`
    or `src/` on Vili's bundled Vitest (`--changed[=<commit>]`
    scoping to Git changes, refused outside Git), reporting
    pass/fail counts and each failure's file, test name, and first
    error.

19. `await startDrive(options)` from `@viliai/vili/testing`
    launches the same runtime as `vili drive` in Node and returns
    strictly a standard Libretto `Drive`
    (`read(request, signal?)`, `act(request)`, `check(request)`,
    `watch(request, onNotice)`, `close()`).

20. `startDrive` accepts these optional settings:

| Option | Meaning | Default when omitted |
| --- | --- | --- |
| `app` | project directory or compiled `dist/app.mjs` path | current working directory |
| `dataDir` | `VILI_DATA` root directory | temporary directory removed on `close()` |
| `profile` | profile name inside `dataDir` ([`data.3`](#profiles-and-device-local-storage)) | `'main'` (created if absent) |
| `join` | `vili1_...` invitation token ([`together.26`](#joining-and-leaving)) | none |
| `clock` | controllable clock from `createClock` ([`command.22`](#vili-test-and-programmatic-driving-viliaivilitesting)) | system wall clock |
| `adapters` | map from declared adapter name ([`ops.9`](#adapters-and-external-service-authentication)) to `{ address?, keys?, token? }` pointing real adapter HTTP requests at local test servers and seeding test credentials | declared origins, unconnected |

21. `startDrive` exposes no internal topic handles, member
    bypasses, or model-interception hooks; callers inspect trees
    and await background work via
    `read({ address, settled: true })`, test multi-member flows
    with multiple drives across profiles, and control time through
    `clock`.

22. `createClock({ at })` creates a virtual clock initialized to
    ISO 8601 instant `at` (default `'2026-01-01T00:00:00.000Z'`)
    exposing `now()`, `set(iso)`, and `await clock.advance(span)`
    ([`project.19`](#spans-of-time)).

23. `clock` governs `useClock()` ([`scenes.23`](#containers)) and
    flow `at` timestamps
    ([`conversations.17`](#flow-functions-and-strands)), and
    `clock.advance(span)` fires all due `after` waits,
    `skipPolicy.timeout` timers, invitation expirations,
    seated-actor `every` wakes, and held-read timeouts in
    chronological order.

24. `await mockModelServer(handler)` starts a local `127.0.0.1`
    OpenAI Chat Completions HTTP/SSE server returning
    `{ address, calls, close() }`, recording each request (`actor`
    from `x-vili-actor`, `session` from `x-vili-session`, `model`,
    `messages`, `tools`, `headers`) in `calls`.

25. `handler(call)` may return a reply string,
    `{ text, toolCalls, usage, costUsd }`, a
    `toolCallReply(name, input)` payload, or `{ status, error }`
    (or throw) to simulate provider errors over Vili's real
    HTTP/SSE model client.

### Vili's built-in provider server (`vili serve`)

26. Any Vili provider responds to `GET /.well-known/vili` (with
    browser CORS allowed on all HTTP endpoints) with
    `{ vili, capabilities, models?, auth? }`: `vili` names its
    series ([`limits.12`](#versions-and-series)), `capabilities`
    lists a subset of `'rooms'`, `'chat'`, `'prompts'`, `'hear'`,
    `'listen'`, and `'speak'`, optional `models` lists `/v1` model
    patterns, and optional `auth` declares
    `{ modes, clientId?, authorize?, device?, token?, revoke? }`
    (`modes` defaulting to `['none']`, `clientId` to `'vili'`).

27. `vili serve` runs Vili's built-in provider server on
    `127.0.0.1` (or `--host`) at `--port` (default `8787`, or a
    random free port in-process), serving `GET /.well-known/vili`
    with `'rooms'` in `capabilities` (requiring
    `Authorization: Bearer` when `--key` or `--key-env` is given,
    and `'none'` otherwise) and the stateless encrypted WebSocket
    room relay at `/rooms`
    ([`together.83`](#provider-room-relay-and-presence)), deleting
    each room once its last socket disconnects.

28. When started with `--prompts <file-or-dir>` and an upstream
    chat provider (`--upstream <preset-or-url>` with
    `--upstream-key` or `--upstream-key-env`), `vili serve` also
    advertises `'chat'` and `'prompts'` at `/.well-known/vili`,
    fills incoming `viliPrompts` requests at
    `/v1/chat/completions` in memory via `fillPrivatePrompts`
    ([`actors.35`](#private-prompts)), and streams the upstream
    reply without ever returning or logging filled prompt text.

29. By default `vili serve` allows at most 500 concurrent rooms, 6
    sockets per room, 5 new rooms and 30 joins per hour per client
    IP, and 120 frames per minute of at most 32 KiB each per
    socket (all overridable via CLI flags), closing sockets that
    exceed a limit, fail to join within 10 seconds, or violate an
    `--origin` browser allowlist.

### Libretto protocol behavior

30. Every Vili drive (`dist/app.mjs`, `dist/web/`, `vili drive`,
    `vili dev` clients, `startDrive`, and seated actors)
    implements Libretto's `read`, `act`, `check`, `watch`,
    `scenes`, and `shape` requests per the Libretto specification.

31. Each drive tracks one open scene address (`/` initially, or
    the invitation scene when started with `join`), running
    middleware, the matched container, and `src/layout.ts` on
    `read` to answer `{ version, tree }`,
    `{ version, since, changes }`, or `{ moved }`.

32. Both `read` and `act` (when `at` is supplied) support
    Libretto's `part` and `last` view parameters, returning
    `{ part, cut }` and scoping diffs and held-read wakeups to
    that view.

33. Reads with `wait` or `settled` hold for at most 30 seconds
    (aborting immediately without leaked timers when `AbortSignal`
    aborts or the drive closes), and responses include
    `busy: true` whenever a displayed conversation is running a
    flow step, awaiting a model or operation call, or streaming a
    `writing` message.

34. Each `act` executes its press on arrival without client `key`
    deduplication (relying on Vili's journal for flow and `play`
    crash replay), and refuses an `act` carrying `at` with `stale`
    only when the app's build changed under the drive since `at`
    was read.

35. A refused `act` or `check` returns Libretto's refusal payload
    carrying `stale`, `gone` (mismatched open address or missing
    action path), `invalid` (with per-argument `issues`), `off`,
    or the Vili error code thrown by `run` or `check`
    ([`limits.5`](#runtime-error-codes)).

36. A `read` never refuses with `gone` or `forbidden` unless a
    custom `errorScene` itself throws
    ([`scenes.74`](#the-error-scene)), returning the error scene's
    tree at the requested address instead
    ([`scenes.71`](#the-error-scene)).

37. A single database accepts at most 32 concurrent drives in one
    process (refusing a 33rd with `app_refused`), and calling
    `close()` immediately releases the drive's scene
    subscriptions, watches, and held reads.

## 14. Limits, refusals and versions

Runtime and build refusals, the 15 runtime error codes of Vili
0.1.0, the generated index of quantitative limits, and version and
series compatibility rules. Its rules are cited as `limits.N`.

### Refusals

1. A **refusal** rejects an invalid or disallowed operation
   without modifying state, carrying an English message formatted
   for a driver ([`data.20`](#settings)) and, at runtime, an error
   code ([`limits.5`](#runtime-error-codes)).

2. Inside application TypeScript or JavaScript code a refused SDK
   call throws an `Error` with `message` and `code`, whereas over
   a Libretto drive a refused request returns a structured refusal
   response without crashing the host
   ([`command.35`](#libretto-protocol-behavior)).

3. Build-time refusals from `vili build` carry no runtime error
   code and always identify the offending file plus the key or
   source line when available
   ([`command.8`](#vili-new-and-vili-build)).

4. Every limit refusal names the exceeded limit, and every refusal
   caused by a specific file, key, field, or member names it.

### Runtime error codes

5. Vili 0.1.0 uses exactly these 15 runtime error codes and no
   others:

| Code | Says | Rules that refuse with it |
| --- | --- | --- |
| `app_invalid` | input, declaration, or payload violates its required schema, format, or size bound | [`topics.35`](#reading-and-updating-fields), [`conversations.4`](#conversation-kind-files), [`conversations.23`](#flow-functions-and-strands), [`conversations.45`](#asking-a-model), [`conversations.80`](#closing-a-conversation), [`ops.18`](#adapter-reads-writes-and-reconciliation), [`ops.19`](#adapter-reads-writes-and-reconciliation), [`ops.20`](#adapter-reads-writes-and-reconciliation), [`together.15`](#invitations), [`together.21`](#invitations), [`together.51`](#audience-restricted-messages-and-sub-conversations), [`together.60`](#the-lobby), [`together.61`](#the-lobby), [`together.65`](#seated-actors), [`voice.24`](#voice-in-the-libretto-tree), [`data.13`](#database-contents-and-size-limits), [`data.18`](#settings), [`data.26`](#useprofile-and-useprofiles) |
| `app_refused` | request is well-formed but disallowed in this context, state, or member role | [`topics.44`](#the-built-in-set-operation), [`topics.46`](#child-topics), [`topics.73`](#collections-1), [`conversations.12`](#starting-and-looking-up-conversations), [`conversations.29`](#waits), [`conversations.38`](#waits), [`conversations.39`](#waits), [`conversations.41`](#waits), [`conversations.76`](#conversation-handle-inside-a-scene), [`conversations.78`](#conversation-handle-inside-a-scene), [`conversations.81`](#closing-a-conversation), [`conversations.83`](#closing-a-conversation), [`actors.5`](#actor-files-and-definition-modes), [`actors.9`](#models-and-generation-settings), [`actors.35`](#private-prompts), [`ops.21`](#adapter-reads-writes-and-reconciliation), [`ops.26`](#adapter-reads-writes-and-reconciliation), [`ops.29`](#adapter-reads-writes-and-reconciliation), [`ops.41`](#approval-policies-and-implied-consent), [`ops.44`](#approval-policies-and-implied-consent), [`ops.57`](#multi-part-approvals), [`ops.66`](#answering-an-approval), [`ops.71`](#answering-an-approval), [`ops.80`](#withdrawing-a-pending-approval), [`scenes.45`](#actions-and-live-controls), [`scenes.62`](#navigation-middleware-and-layout), [`together.5`](#shared-topics-and-seats), [`together.6`](#shared-topics-and-seats), [`together.9`](#shared-topics-and-seats), [`together.14`](#invitations), [`together.15`](#invitations), [`together.20`](#invitations), [`together.34`](#joining-and-leaving), [`together.35`](#joining-and-leaving), [`together.36`](#joining-and-leaving), [`together.41`](#guest-readwrite-access-and-maskts), [`together.62`](#the-lobby), [`together.65`](#seated-actors), [`together.71`](#seated-actors), [`together.83`](#provider-room-relay-and-presence), [`voice.14`](#local-host-conversation-voice-mode), [`data.16`](#revision-persistence), [`data.21`](#topic-deletion-and-guest-local-copies), [`data.26`](#useprofile-and-useprofiles), [`command.37`](#libretto-protocol-behavior) |
| `app_conflict` | target state moved past the version or revision read by the caller, or an open `'uncertain'` write blocks a new write on the same adapter | [`topics.27`](#reading-and-updating-fields), [`topics.30`](#reading-and-updating-fields), [`topics.32`](#reading-and-updating-fields), [`topics.49`](#child-topics), [`topics.75`](#collections-1), [`ops.28`](#adapter-reads-writes-and-reconciliation), [`ops.29`](#adapter-reads-writes-and-reconciliation), [`ops.81`](#withdrawing-a-pending-approval) |
| `app_failed` | uncaught runtime failure inside container, layout, middleware, or host dependency | [`scenes.71`](#the-error-scene) |
| `not_found` | target resource does not exist (such as an unstarted conversation) | [`conversations.14`](#starting-and-looking-up-conversations) |
| `outside_scope` | caller is not a permitted participant of the target sub-conversation | [`together.55`](#audience-restricted-messages-and-sub-conversations) |
| `host_away` | operation requires the shared topic's owner host, which is currently unreachable | [`together.89`](#provider-room-relay-and-presence), [`data.23`](#topic-deletion-and-guest-local-copies) |
| `build_differs` | shared topic host runs a different compiled build id than this drive | [`scenes.71`](#the-error-scene), [`together.31`](#joining-and-leaving) |
| `conversation_no_turn` | member attempted to speak when no open member ask includes them | [`conversations.30`](#waits) |
| `topic_busy` | topic cannot be deleted while a conversation inside it is actively answering | [`topics.51`](#child-topics) |
| `topic_deleted` | operation targeted a topic handle whose topic has been deleted | [`topics.52`](#child-topics) |
| `voice_unavailable` | voice is disabled on the conversation kind or no enabled profile provider delivers the required speech capability | [`voice.5`](#speech-routing-through-ordered-profile-providers), [`voice.14`](#local-host-conversation-voice-mode) |
| `voice_mode_on` | read-aloud cannot start while conversation voice mode is active | [`voice.32`](#spoken-message-text-spoken-narration-and-read-aloud) |
| `call_unpaid` | no enabled profile provider supports the model required for the active variant, or the profile's spending cap is reached | [`actors.28`](#routing-through-ordered-profile-providers), [`actors.29`](#routing-through-ordered-profile-providers), [`actors.34`](#private-prompts), [`voice.6`](#speech-routing-through-ordered-profile-providers), [`data.10`](#profiles-and-device-local-storage) |
| `adapter_unconnected` | operation called an authenticated adapter whose credentials are missing or signed out on the owner's profile | [`ops.16`](#adapters-and-external-service-authentication) |

6. Over a Libretto drive, `act` and `check` may also refuse with
   Libretto's protocol codes `stale`, `gone`, `invalid`, or `off`
   ([`command.35`](#libretto-protocol-behavior)), and `gone` and
   `forbidden` also appear in `useError()`
   ([`scenes.71`](#the-error-scene)).

7. CLI failures report via process exit codes `0`, `1`, and `2`
   ([`command.5`](#the-vili-cli)), and a provider's `/rooms` relay
   closes connections that violate its limits
   ([`command.29`](#vilis-built-in-provider-server-vili-serve)).

### Quantitative limits index

8. Each quantitative bound is defined once in the rule governing
   that feature; `pnpm spec tables` generates this index, and the
   individual rule governs if any discrepancy ever arises:

| Chapter | Rules that state a limit |
| --- | --- |
| 2. An app's project | [`project.6`](#src), [`project.9`](#src), [`project.17`](#code-size-and-packages), [`project.22`](#prompt-files), [`project.25`](#prompt-files), [`project.26`](#prompt-files) |
| 3. The app file | [`appfile.1`](#keys) |
| 4. Topics and fields | [`topics.30`](#reading-and-updating-fields), [`topics.47`](#child-topics), [`topics.56`](#parent-capabilities-handed-to-a-child-childkinds), [`topics.64`](#collections-1), [`topics.67`](#collections-1), [`topics.74`](#collections-1) |
| 5. Conversations and flows | [`conversations.4`](#conversation-kind-files), [`conversations.10`](#starting-and-looking-up-conversations), [`conversations.17`](#flow-functions-and-strands), [`conversations.22`](#flow-functions-and-strands), [`conversations.23`](#flow-functions-and-strands), [`conversations.25`](#flow-functions-and-strands), [`conversations.31`](#waits), [`conversations.32`](#waits), [`conversations.37`](#waits), [`conversations.38`](#waits), [`conversations.39`](#waits), [`conversations.41`](#waits), [`conversations.46`](#asking-a-model), [`conversations.47`](#asking-a-model), [`conversations.48`](#asking-a-model), [`conversations.57`](#asking-a-model), [`conversations.58`](#asking-a-model), [`conversations.62`](#compaction), [`conversations.63`](#compaction), [`conversations.75`](#conversation-handle-inside-a-scene) |
| 6. Actors and models | [`actors.2`](#actor-files-and-definition-modes), [`actors.3`](#actor-files-and-definition-modes), [`actors.6`](#models-and-generation-settings), [`actors.10`](#variants), [`actors.44`](#usage-and-cost-accounting), [`actors.46`](#usage-and-cost-accounting) |
| 7. Operations, adapters, and approvals | [`ops.3`](#declaring-and-calling-operations), [`ops.4`](#declaring-and-calling-operations), [`ops.9`](#adapters-and-external-service-authentication), [`ops.10`](#adapters-and-external-service-authentication), [`ops.12`](#adapters-and-external-service-authentication), [`ops.13`](#adapters-and-external-service-authentication), [`ops.19`](#adapter-reads-writes-and-reconciliation), [`ops.21`](#adapter-reads-writes-and-reconciliation), [`ops.48`](#immediate-execution-versus-pending-approvals), [`ops.56`](#multi-part-approvals), [`ops.85`](#reading-approvals-in-code) |
| 8. Scenes | [`scenes.3`](#scene-files), [`scenes.5`](#scene-declaration-and-addresses), [`scenes.6`](#scene-declaration-and-addresses), [`scenes.23`](#containers), [`scenes.50`](#action-drafts), [`scenes.65`](#navigation-middleware-and-layout) |
| 10. Together | [`together.2`](#shared-topics-and-seats), [`together.13`](#shared-topics-and-seats), [`together.15`](#invitations), [`together.29`](#joining-and-leaving), [`together.42`](#guest-readwrite-access-and-maskts), [`together.60`](#the-lobby), [`together.71`](#seated-actors), [`together.72`](#seated-actors), [`together.79`](#seated-actors-with-custom-play-code), [`together.81`](#seated-actors-with-custom-play-code), [`together.82`](#seated-actors-with-custom-play-code), [`together.87`](#provider-room-relay-and-presence), [`together.89`](#provider-room-relay-and-presence) |
| 11. Voice | [`voice.4`](#speech-routing-through-ordered-profile-providers), [`voice.10`](#actor-voices), [`voice.11`](#local-host-conversation-voice-mode), [`voice.13`](#local-host-conversation-voice-mode), [`voice.15`](#local-host-conversation-voice-mode), [`voice.19`](#local-host-conversation-voice-mode), [`voice.23`](#voice-in-the-libretto-tree), [`voice.31`](#spoken-message-text-spoken-narration-and-read-aloud) |
| 12. Profiles and data | [`data.3`](#profiles-and-device-local-storage), [`data.13`](#database-contents-and-size-limits), [`data.15`](#revision-persistence), [`data.17`](#settings), [`data.19`](#settings) |
| 13. The command and drives | [`command.29`](#vilis-built-in-provider-server-vili-serve), [`command.33`](#libretto-protocol-behavior), [`command.37`](#libretto-protocol-behavior) |

9. The room-relay bounds in
   [`command.29`](#vilis-built-in-provider-server-vili-serve) are
   default limits of `vili serve`, overridable via CLI flags.

10. Any internal safeguard not stated as a rule belongs to Vili
    and may change, refusing with a clear message naming the bound
    if hit.

### Versions and series

11. Vili 0.1.0 carries a single unified version across this
    specification and `@viliai/vili` (including the SDK, `vili`
    CLI, and `vili serve`).

12. Versions follow `major.minor.patch`, where a **series** shares
    `0.<minor>` prior to `1.0` (such as `0.1`) and `<major>` from
    `1.0` onward.

13. Within a series the public contract relied on by apps never
    breaks: patch releases only fix defects or add
    backwards-compatible capabilities, whereas a new series (such
    as `0.2`) may redesign any rule.

14. After `0.1.0` is published, every subsequent release documents
    additions, changes, and removals in `CHANGELOG.md` with rule
    citations and upgrade steps.

15. An app's `package.json` must pin `@viliai/vili` to one exact
    `major.minor.patch` version in `dependencies` or
    `devDependencies`, and `vili build` refuses version ranges or
    missing pins by naming an exact version to write.

16. `vili build` runs the project's installed `@viliai/vili`
    ([`command.1`](#the-vili-cli)) and refuses projects whose
    pinned version belongs to a different series, naming both
    versions.

17. Upgrading an app to a new series is an explicit author change
    updating the pinned version in `package.json` and applying
    that series's `CHANGELOG.md` notes.

18. The `version` field in an app's own `package.json` belongs to
    the author and is ignored by Vili, which identifies builds by
    build id ([`command.12`](#vili-new-and-vili-build)).

19. Every compiled bundle in `dist/` stamps the exact Vili version
    that produced it.

20. Prior to `1.0`, local profile storage in `VILI_DATA` and
    browser `IndexedDB` written under one `0.<minor>` series is
    not guaranteed to open without migration under the next
    series.

21. All drives in a shared topic run the same build id
    ([`together.31`](#joining-and-leaving)) and Vili version, and
    `vili serve` announces its Vili series at `/.well-known/vili`
    and during `/rooms` join, rejecting drives from other series.
