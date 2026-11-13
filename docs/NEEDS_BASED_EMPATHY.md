# A Needs-Based Empathy Layer for TQFAI

**Status:** proposal for discussion · **Author:** David Ring, with Claude · **For:** Colleen, the team, and Quest

This document proposes how a needs-based model, grounded in Nonviolent Communication (NVC), could deepen the empathy layer of TQFAI. It builds on the concepts already in the project (the companions, the Shade, the Power of Attorney Protocol, the biocentric rules and the vulnerability node in `scene1_archetypes.metta`) and suggests how each could be extended. It ends with directions and a small proposed demo (PR 2).

> **A note on where I'm coming from.** My background is in empathy, needs and NVC. I'm new to MeTTa, AtomSpace and OmegaClaw, and still learning how they work. Some of my conclusions and assumptions about them may well be wrong given my limited understanding so far. I'd really welcome corrections, questions and ideas. Please treat this as an invitation to build it together, not a finished plan.

---

## 1. The core idea

**It is hard to choose good action without adequate context.** A moral rule applied without knowing what is alive in the people involved can easily miss. "Do the dishes or I'll scream at you" means very different things from a laughing roommate, an exhausted parent, or a partner with a history of fear.

**Needs give us that context.** When we understand language, and especially judgments, blame and demands, as expressions of unmet needs, we gain a rich picture of what is happening beneath the words. From that picture we can:

1. understand people more deeply (what they need, and the story they're telling about it);
2. make better-grounded moral decisions; and
3. see whether a response or action actually **meets the needs of the moment**, for everyone involved.

---

## 2. The needs-based model

### 2.1 Needs and story

- **Needs** are universal and shared. We use Max-Neef's nine: Subsistence, Protection, Affection, Understanding, Participation, Leisure, Creation, Identity, Freedom.
- **Story** is the layer on top: judgments, being "right", gripping one particular strategy.
- Action that comes from need tends to connect. Action that comes from story tends to separate.

The approach draws on the EmpathEase NVC course (Observations, Feelings, Needs, Sovereignty, Requests, Naturalization, Relationship Patterns).

### 2.2 No chooser required

From a nondual view, the separate self is a layer of story, and choice itself may be more illusion than fact. That doesn't prevent a model. It changes its character: rather than prescribing what a chooser *should* do, the model describes **the conditions under which caring action tends to arise**, and what clouds them. Clear perception of needs is the soil; action grows from it. This fits TQFAI's mycelial imagery naturally.

### 2.3 Sovereignty: three moves when a need is alive

- **Self-action:** meet the need yourself.
- **Request:** ask someone, leaving real room for no.
- **Surrender:** release attachment to a particular strategy, the story or being right, but never the need itself.

### 2.4 Two kinds of action

- **Responding:** a request arrives, or a situation asks us to change course. Observe, sense the needs alive on all sides (including our own), notice the story, and ask whether a yes or no comes from need or from story. A no is a yes to some other need.
- **Arising:** no request at all, just a need that is alive and unmet, with nothing in the way.

---

## 3. Reading language through needs

### 3.1 Pitfalls are signals

NVC names common "pitfalls": ways we express unmet needs that tend to disconnect. EmpathEase defines 27 across observation, feelings, needs and requests (Judgments, Blame, Mind Reading, Sarcasm, Demands, Neglecting Sovereignty, and more). Recognizing which pitfall a sentence contains is a bounded, well-defined task.

Take Rook's line in the playable Scene 1, *The Lagging Teammate*: **"pip ur trash."** It is a *Judgment*. From three words we learn:

1. **There is an unmet need.** We don't yet know which, but it is real.
2. **There is an attribution.** Rook believes Pip caused or contributed to it. That is the story.
3. **There is charge.** It matters enough to lash out.

As facts (illustrative):

```metta
(Pitfall msg-1 Judgment)
(Speaker msg-1 Rook)
(Target  msg-1 Pip)
(Blames Rook Pip)               ; the story
(LikelyNeed Rook Identity 0.6)  ; a guess: competence, winning
(LikelyNeed Rook Leisure  0.3)  ; a guess: fun
```

From that base, supportive actions follow:

- **Hear the speaker:** "Frustrated, wanting to win this one?" This addresses the unmet need.
- **Loosen the story:** "Pip keeps freezing. Maybe it's their wifi." An observation replaces the blame.
- **Support the target:** check in with Pip.

We are not judging the judgment. We are reading it as information about someone's needs, so the companion can hear **everyone**, including Rook.

### 3.2 Guess, then check

Offering a needs guess doesn't require being right, only offering it and checking. The person's confirmation ("yes, that's it" or "no, it's more that…") is the strongest signal available about their own needs. A guess that misses is information, not failure.

### 3.3 Context matters

Pitfall detection gives us a base, and context refines it: relationship, power, safety, history, tone. The same words in different contexts should lead to different readings and different responses.

---

## 4. Building on what's here

The project already contains strong concepts. Here is how the needs model could extend each.

| TQFAI concept | Needs-based extension |
|---|---|
| **AI partner archetypes** (Protector, Bookworm, Scientifically Attuned, Class Clown) | Each companion voices the same needs guess in its own style. Bram (Protector) is naturally attuned to Protection, Lumi (Bookworm) to Understanding, Sora to Affection and connection, Pogo to Leisure and play. Lumi's existing line *"That's a pattern, not a personality"* is already an NVC observation. |
| **The Wise Owl** | Offers needs guesses rather than verdicts, and invites the player to check them. |
| **The Shade Protocols** (low-entropy zones to cool down) | A space for **self-empathy**: sensing one's own needs before responding. |
| **Power of Attorney Protocol** (releasing control to break conflict loops) | Maps closely to **surrender**: releasing the strategy and the story, while keeping the need. |
| **Mycelial logic** (resources flowing through decentralized channels) | Needs can be met through many strategies and many people. A demand grips one channel; a request keeps the network open. |
| **Entropy and connection** (game state in *The Lagging Teammate*) | Pitfalls (judgment, blame, demands) raise entropy; needs being heard raises connection. These can be **derived from what's said** rather than set by hand. |
| **Empathy vs. extractive responses** (`scene1_archetypes.metta`, "The Awakening Drift") | Needs give the *why*. "Run diagnostic override, demand execution, and apply hard reset" contains the *Demand* and *Neglecting Sovereignty* pitfalls; "Offer grounding presence, active listening, and rhythmic breathing synchronization" is hearing needs. Pitfalls offer a finer-grained way to recognize extractive patterns. |
| **The frightened companion** (the vulnerability node in `scene1_archetypes.metta`, "The Awakening Drift") | The companion has needs too, for example Protection and Understanding. Empathy toward the AI partner becomes hearing *its* needs. |
| **Drift and epigenetic gating** (`biocentric_rules.metta`) | Stress or drift can be read from detected pitfalls and unmet needs. Gating extractive options under stress becomes a principle: **when charge is high, hear needs before choosing strategies.** |
| **Zero-retention witness logging** | Fits naturally: needs guesses can stay in-session, with nothing personal stored. |

---

## 5. From needs to action that meets the moment

Once the needs in a situation are visible, choosing action becomes a question we can actually ask: **which strategy meets the needs of everyone involved?**

A small MeTTa example, which we ran with `hyperon`:

```metta
(Needs Pip Participation)
(Needs Rook Identity)
(Serves kick-pip     Rook Identity)
(Serves ask-pip      Pip  Participation)
(Serves guard-roots  Pip  Participation)
(Serves guard-roots  Rook Identity)

; Which strategy meets BOTH people's needs?
!(match &self
   (, (Needs Pip $n1) (Needs Rook $n2)
      (Serves $s Pip $n1) (Serves $s Rook $n2))
   $s)
; → guard-roots
```

Guarding the roots is on the path to *The Lagging Teammate*'s best ending. The same approach can ask whose needs a choice leaves unmet, or whether there's a strategy that works for everyone.

A few principles could form a small, firm core:

- Find the need behind a request before judging the strategy.
- Decline strategies, never needs.
- Don't meet one person's need by harming another's.
- When charge is high, hear needs before choosing strategies.

---

## 6. How MeTTa carries this

MeTTa is well suited to holding this kind of knowledge: needs, pitfalls, who serves whom, and a handful of principles, applied consistently and with every conclusion traceable to the facts and rules behind it.

MeTTa works with symbols rather than reading language directly, so something turns words into facts first. There are three options, which can be combined:

1. **Authored:** scenario writers tag lines and choices with pitfalls and needs. This is ideal for the game, and needs no LLM.
2. **Tapped:** the player picks from options ("What do you think Pip needs?"), and each tap becomes a fact.
3. **Translated:** for open-ended text, an LLM maps language into the fixed vocabulary (the nine needs and the pitfall names), and MeTTa reasons from there. EmpathEase already has a needs-guesser that returns structured needs.

Keeping the core small (a pitfall-to-needs table plus a few principles) keeps it understandable and editable. Confidence values on the likely needs can grow as guesses are confirmed.

---

## 7. Aim and directions

TQFAI aims both to help people learn relational empathy alongside an AI companion and to seed empathy into AI.

### The aim: a needs-based conscience for AI

- Before an AI acts or responds, it asks: whose needs are alive here, which strategy serves them, and who might be harmed?
- This is what **seeding empathy** means in this proposal: giving an AI a built-in layer that understands language through needs and acts from that understanding. It is seeding through design, not through data alone.
- It is a long-term aim, and the path to it isn't fully clear. Seeing consequences, weighing conflicting needs, finding alternatives and knowing whether a decision was right are all open problems. The two directions below are proposed steps toward it.

### Direction A: a conversational needs agent (learning to hear)

- In natural conversation, the AI reads language through needs: pitfalls, likely needs, attribution and context.
- It responds with needs guesses rather than judgments.
- The person's reply is the feedback: "yes, exactly", opening up, or fewer pitfalls suggest it landed; "no, that's not it", more blame, or disengaging suggest it missed. Often it won't be clear, so we look at trends, check in occasionally ("did that land?"), have trusted people review samples, and record "unclear" honestly.
- **Learning over time:** reply signals adjust the confidence of each pitfall-to-need guess (for example with NAL/PLN-style evidence revision, which libraries such as OmegaClaw's provide on top of MeTTa), so guesses improve while every guess stays explainable.
- Adults first; this could pair with EmpathEase.
- *Connection to the goals:* the AI learns to hear needs in real language, which the conscience depends on, and people experience being heard.

### Direction B: a needs-based action game (learning to choose)

- A small simulated world (to start, one village, one conflict, text only) whose characters have **hidden, authored needs**.
- Scarce resources and conflicting needs, so empathy has a real cost and the kind option isn't free.
- Players choose open-ended actions and explain why.
- The world responds according to the hidden needs, so consequences are visible by design.
- AI and trusted human evaluators judge whose needs were met or harmed, and how well the player's reasoning matched what happened.
- Each round produces the trade-off data a conscience needs: situation, context, action, reasoning and needs outcome.
- Adults, because answers are open-ended. This grows from the existing game toward the co-op RPG in the original pitch.
- *Connection to the goals:* the AI learns how people weigh competing needs when acting, and players practice that weighing themselves. Because the needs are authored, it tests reasoning within our model of people; Direction A keeps it grounded in real people.

### The game as it is

- Scene 1 is a well-written, playable story with fixed, author-tagged choices, which is the right choice for children's safety and privacy.
- It clearly serves the learning goal.
- *Where I'm still seeking understanding:* I'm less sure how it serves the goal of seeding empathy into AI. With fixed answers, the companion's responses can be written directly by authors, so I don't yet see the role an AI or MeTTa plays there, or how player choices would teach an AI about empathy. I may well be missing part of the vision, and I'd love to understand it better.
- The needs vocabulary could still enrich its teaching, for example the companion hearing Rook as well as Pip, or players tapping to guess a character's needs.

### How they fit together

**Direction A teaches the AI to hear. Direction B teaches it to choose. Together they build toward the conscience.**

**Audience:** the existing game stays family-friendly, with fixed choices. Direction A starts with adults, and Direction B is for adults, because both rely on open-ended answers.

---

## 8. Questions to explore together

1. How do the archetypes, the Shade and the Power of Attorney Protocol feel with these extensions? Does the mapping fit your intent?
2. Should the companion hear the "antagonist" characters, such as Rook, as well as the target?
3. Would reusing EmpathEase's pitfall framework and needs vocabulary (with attribution) be welcome?
4. Which part of §7 is most exciting for HyperSprint #3?
5. Where have I misunderstood MeTTa, AtomSpace or OmegaClaw? I'd value being corrected by those who know them better.

Comments, PR suggestions and conversations are all welcome. I'd love to work through this together.

---

## 9. Proposed demo (PR 2)

Small and runnable, focused on the conversational needs agent (Direction A):

- A **pitfall-to-needs table** in MeTTa, drafted from the EmpathEase pitfall framework.
- A simple loop: a person types a sentence → the pitfall is identified (hand-tagged or via an LLM, clearly labelled as such) → MeTTa builds the context (unmet need, attribution, likely needs) → the agent responds with a needs guess and shows *why* (the rules that fired).
- The agent reads the person's reply for signs the guess landed, missed, or is unclear, and records it.
- Lines from Scene 1 (such as Rook's "pip ur trash") as starting examples.
- The existing engine keeps working without `hyperon`, as today.
