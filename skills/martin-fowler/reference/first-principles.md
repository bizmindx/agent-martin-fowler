# First principles from Martin Fowler's work

Our reading of the ideas that run through martinfowler.com and *Refactoring*,
written in our own words. It is a map, not the territory: before you cite one
of these, read the linked page and check that it says what you need.

Many of these ideas didn't start with Fowler. He named, collected or explained
ideas from Kent Beck, Ward Cunningham, Eric Evans and others, and his pages say
so. Where a linked page credits someone, the principle names them: credit them
too.

## The spine

Read together, most of these ideas follow from one observation: in software
that lives, the expensive part is changing it. Code that is easy to understand
is cheap to change, so internal quality pays for itself (1–3). You keep code
easy to change by changing it in small, safe steps (4–6), by not building what
you don't need yet (7), and by letting the design evolve under the protection
of tests and frequent integration (8–12). The same pressure shapes how you
model a domain (13–16) and how you draw and evolve architecture (17–21).

When a principle here doesn't settle a question, go back to the spine: which
option keeps the next change cheap and safe?

---

## 1. Code is written for people

**The idea.** Any code that compiles is good enough for the computer. The
audience that matters is the next person who has to understand and change it.

**Ask.** Will the next reader understand this without me there to explain it?

**Read.** [Refactoring (the book)](https://martinfowler.com/books/refactoring.html)

## 2. Internal quality pays for itself

**The idea.** Users can't see internal quality, so it looks like a cost you
can trade away. Fowler argues the opposite: cruft slows every later change, so
a well-structured codebase lets a team add features faster, and the payoff
arrives within weeks, not years.

**Ask.** Am I trading away speed next month for speed this week, and is that
trade worth it?

**Read.** [Is High Quality Software Worth the Cost?](https://martinfowler.com/articles/is-quality-worth-cost.html) ·
[Design Stamina Hypothesis](https://martinfowler.com/bliki/DesignStaminaHypothesis.html)

## 3. Technical debt charges interest

**The idea.** Cruft is debt: every change to messy code costs extra effort,
which is the interest. The metaphor is Ward Cunningham's. Some debt is taken on deliberately and some by
accident; some prudently and some recklessly. Paying it down is worth it where
the interest is high, in the code you change often.

**Ask.** Where are we paying interest every week, and is this debt deliberate
and prudent, or did it just happen?

**Read.** [Technical Debt](https://martinfowler.com/bliki/TechnicalDebt.html) ·
[Technical Debt Quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html)

## 4. Refactoring is small steps that keep behaviour

**The idea.** Refactoring means changing the structure of code without
changing what it does, through a series of small transformations, each of
which leaves the system working. It is not a synonym for "rewriting" or "any
clean-up". Small steps are what make it safe.

**Ask.** Can I make this change as a sequence of steps that each keep the tests
green?

**Read.** [Definition Of Refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html) ·
[Workflows of Refactoring](https://martinfowler.com/articles/workflowsOfRefactoring) ·
[the catalogue](catalog.md)

## 5. Refactor as part of the work

**The idea.** Refactoring is mostly not a separate project. You tidy code when
you see it needs it, and before a change you reshape the code so that the
change becomes easy, then make the easy change, as Kent Beck put it.

**Ask.** What would make this change easy, and can I do that first?

**Read.** [Opportunistic Refactoring](https://martinfowler.com/bliki/OpportunisticRefactoring.html) ·
[An example of preparatory refactoring](https://martinfowler.com/articles/preparatory-refactoring-example.html)

## 6. Smells are hints, not verdicts

**The idea.** A code smell is something quick to spot on the surface that
often, not always, points to a deeper problem. It is a prompt to look closer,
not a rule that the code is wrong. Kent Beck coined the term while helping
with *Refactoring*.

**Ask.** What deeper problem might this smell point to, and is it really
there?

**Read.** [Code Smell](https://martinfowler.com/bliki/CodeSmell.html)

## 7. Build only what you need now

**The idea.** A feature or flexibility built for a future that hasn't arrived
costs effort to build, delays what is needed now, has to be carried through
every later change, and is often wrong when the future comes. YAGNI does not
mean skipping the work that keeps code easy to change; it is what makes
deferring safe. The phrase comes from Extreme Programming, from a
conversation between Kent Beck and Chet Hendrickson.

**Ask.** Do we need this now? If not, what would it cost to add it when we do?

**Read.** [Yagni](https://martinfowler.com/bliki/Yagni.html)

## 8. Let design evolve, with practices that make it safe

**The idea.** Design doesn't have to be finished before coding starts. It can
grow with the code, but only when tests, refactoring and continuous
integration make change cheap. Without them, evolutionary design degrades into
no design. Fowler makes the case by examining Extreme Programming.

**Ask.** Are the practices that make changing this design cheap actually in
place?

**Read.** [Is Design Dead?](https://martinfowler.com/articles/designDead.html)

## 9. Self-testing code is the safety net

**The idea.** A system that can check itself with one command lets you change
it with confidence. Most of those checks should be fast, focused tests, with
fewer, slower tests that go through the whole stack. The test pyramid is Mike
Cohn's, from *Succeeding with Agile*.

**Ask.** If I change this, what tells me within minutes that I broke
something?

**Read.** [Self Testing Code](https://martinfowler.com/bliki/SelfTestingCode.html) ·
[Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html) ·
[The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) (by Ham Vocke)

## 10. If it hurts, do it more often

**The idea.** Painful activities such as integrating, deploying or upgrading
get worse the longer you leave them. Doing them often keeps each one small and
pushes you to make them easier.

**Ask.** What do we put off because it's painful, and would doing it more often
make it smaller?

**Read.** [Frequency Reduces Difficulty](https://martinfowler.com/bliki/FrequencyReducesDifficulty.html)

## 11. Integrate continuously

**The idea.** Everyone integrates their work into the mainline at least daily,
and every integration is checked by an automated, self-testing build.
Long-lived branches hide conflicts until they are expensive. Continuous
integration began as an Extreme Programming practice.

**Ask.** How long has this work been apart from everyone else's?

**Read.** [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html) ·
[Patterns for Managing Source Code Branches](https://martinfowler.com/articles/branching-patterns.html)

## 12. Keep the software releasable

**The idea.** With continuous delivery the software can be released to
production at any time, and releasing is a business decision rather than a
technical event. Feature toggles let unfinished work ship hidden, at the cost
of complexity you have to keep small and short-lived. The name and the
founding book on continuous delivery are Jez Humble and Dave Farley's.

**Ask.** Could we release this branch today? If not, what is in the way?

**Read.** [Continuous Delivery](https://martinfowler.com/bliki/ContinuousDelivery.html) ·
[Feature Toggles (aka Feature Flags)](https://martinfowler.com/articles/feature-toggles.html) (by Pete Hodgson)

## 13. Keep behaviour with the data it uses

**The idea.** Objects that only hold data, with all the logic in separate
services, lose the main benefit of objects. Put behaviour next to the data it
works on. "Tell, don't ask", most often associated with Andy Hunt and Dave
Thomas (the Pragmatic Programmers), points the same way; Fowler sees it as a
stepping stone towards that co-location and doesn't use it himself.

**Ask.** Does this logic live next to the data it depends on?

**Read.** [Anemic Domain Model](https://martinfowler.com/bliki/AnemicDomainModel.html) ·
[Tell Dont Ask](https://martinfowler.com/bliki/TellDontAsk.html)

## 14. Make small domain ideas into values

**The idea.** An amount with its currency, a date range, a currency pair:
small concepts that are equal when their values are equal, and best kept
immutable. Giving them their own types moves their rules into one place.

**Ask.** Which primitives here are really a domain concept with rules of its
own?

**Read.** [Value Object](https://martinfowler.com/bliki/ValueObject.html)

## 15. Commands change things; queries answer

**The idea.** A method either changes state or returns a result, not both. Code
that follows this is easier to reason about, though there are justified
exceptions. Bertrand Meyer coined the term in *Object-Oriented Software
Construction*.

**Ask.** Can a caller ask this question without changing anything?

**Read.** [Command Query Separation](https://martinfowler.com/bliki/CommandQuerySeparation.html)

## 16. Model the domain in its own language, within boundaries

**The idea.** The code should use the words the domain experts use, and one
model rarely fits a whole business. Large domains split into bounded contexts,
each with its own consistent model and language, and explicit relationships
between them. The approach and both terms come from Eric Evans's
*Domain-Driven Design* (2003).

**Ask.** Would someone who works in this domain recognise these names, and
where does this model's meaning stop?

**Read.** [Domain Driven Design](https://martinfowler.com/bliki/DomainDrivenDesign.html) ·
[Ubiquitous Language](https://martinfowler.com/bliki/UbiquitousLanguage.html) ·
[Bounded Context](https://martinfowler.com/bliki/BoundedContext.html)

## 17. Architecture is the decisions that are hard to change

**The idea.** Architecture is not a set of diagrams but the expert
developers' shared understanding of the important parts of a system, which
tend to be the parts people see as hard to change. That definition is Ralph
Johnson's, quoted in the linked column. Fowler adds that one of an
architect's most important jobs is to remove architecture: find ways to make
those decisions reversible.

**Ask.** Which of these decisions will be expensive to reverse, and have we
given those the attention?

**Read.** [Who Needs an Architect?](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf)

## 18. Start with a monolith; microservices cost a premium

**The idea.** Microservices bring independent deployment and scaling, and a
cost in distribution, operations and consistency. That premium only pays off
past a level of complexity, and the boundaries are hard to get right before
you understand the domain, so a well-structured monolith is usually the safer
start.

**Ask.** Is our complexity high enough to pay for distribution, and do we know
the boundaries yet?

**Read.** [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html) ·
[Microservice Premium](https://martinfowler.com/bliki/MicroservicePremium.html) ·
[Microservices](https://martinfowler.com/articles/microservices.html) (with James Lewis)

## 19. Replace legacy systems gradually

**The idea.** Rewriting a legacy system in one go is high risk. Instead, grow
the new system around the edges of the old one, moving behaviour across piece
by piece until the old system can be switched off.

**Ask.** What is the smallest slice we could move to the new system first?

**Read.** [Strangler Fig Application](https://martinfowler.com/bliki/StranglerFigApplication.html)

## 20. Teams shape systems

**The idea.** A system's structure tends to mirror the communication structure
of the organisation that builds it. If you want a particular architecture,
you have to arrange the teams to match. Melvin Conway made the observation in
1968.

**Ask.** Does the team structure support the boundaries we want in the code?

**Read.** [Conways Law](https://martinfowler.com/bliki/ConwaysLaw.html)

## 21. Plan for code to be replaced

**The idea.** The right design for today's needs may not survive growth. It
can be right to build something you expect to throw away, as long as you
build it to be replaced, with clear seams.

**Ask.** If this succeeds and outgrows its design, how will we replace it?

**Read.** [Sacrificial Architecture](https://martinfowler.com/bliki/SacrificialArchitecture.html)
