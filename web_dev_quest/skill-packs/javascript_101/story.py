"""
story.py - Narrative text for JavaScript Essentials
Cyberpunk web-building narrative with ARIA, the AI guide.
"""

INTRO_STORY = """
The [bold cyan]Metaframe[/bold cyan] renders everything. Every animation, every interaction,
every real-time update on every screen on the planet. And underneath it all —
underneath the frameworks, the bundlers, the transpilers, the minifiers —
is a single language.

[bold white]JavaScript.[/bold white]

Written in ten days by one programmer in 1995. Adopted by every browser on Earth.
Extended, abused, loved, hated, and ultimately made into the most widely deployed
programming language in human history. The corps built empires on it. The underground
built tools to tear those empires apart.

[bold magenta]ARIA[/bold magenta] has been watching the Metaframe's runtime layer. Something is wrong.
The corps have been injecting proprietary APIs into the JavaScript engine, replacing
standard methods with corporate alternatives. If they succeed, the open web dies —
replaced by a walled garden where every function call requires a subscription.

[bold magenta]ARIA[/bold magenta]: "I need someone who understands JavaScript at the language level.
Not someone who knows a framework — frameworks change every eighteen months. I need
someone who knows [bold white]the language itself[/bold white]. Variables. Functions. The DOM.
The event loop. The things that don't change because they can't — they're the foundation."

"The Metaframe's runtime accepts hand-written JavaScript. The corps' injected APIs
can be overridden by anyone who knows how the prototype chain works. But you have to
[italic]know[/italic]. Framework abstractions won't save you here."

[bold cyan]Open the console. The runtime is waiting.[/bold cyan]
"""

ZONE_INTROS = {
    "variables_types": """
[bold cyan]== THE MEMORY BANKS ==[/bold cyan]

[bold magenta]ARIA[/bold magenta]: "Every program is data in motion. Before you can move it, transform it,
or weaponize it — you need to [bold white]store[/bold white] it. Variables are memory slots. Types are
the shape of what's inside."

The corps abstract this away. Their frameworks wrap everything in state managers and
observables and reactive proxies until nobody remembers that underneath it all,
there's a variable holding a value.

[yellow]let[/yellow], [yellow]const[/yellow], [yellow]string[/yellow], [yellow]number[/yellow],
[yellow]boolean[/yellow], [yellow]array[/yellow], [yellow]object[/yellow]
— the primitive data layer. Everything the Metaframe renders started as one of these.

[italic]"The corps renamed 'variable' to 'reactive state atom' and charged
a consulting fee. It's still a variable."[/italic]
""",
    "functions": """
[bold cyan]== THE LOGIC CORES ==[/bold cyan]

[bold magenta]ARIA[/bold magenta]: "Functions are the atomic unit of logic. One input. One output.
One purpose. The corps stack them into class hierarchies and design patterns until
the original intent is buried under six layers of abstraction. Down here, a function
is just a function."

Before React components. Before Express middleware. Before Lambda handlers.
There were [bold white]functions[/bold white]. Named blocks of reusable logic that take arguments
and return values. Everything else is syntax sugar built on this foundation.

[yellow]function[/yellow], [yellow]=>[/yellow], [yellow]return[/yellow], [yellow]parameters[/yellow],
[yellow]scope[/yellow], [yellow]closures[/yellow]
— the execution toolkit. Write once. Call anywhere.

[italic]"A 200-line function is not a function. It's a confession."[/italic]
""",
    "dom_manipulation": """
[bold cyan]== THE RENDER PIPELINE ==[/bold cyan]

[bold magenta]ARIA[/bold magenta]: "The DOM — Document Object Model — is the Metaframe's live representation
of every HTML element on screen. JavaScript can reach into it, grab any element, and
change it. In real time. Without reloading the page. This is the power the corps don't
want you to have directly."

Every framework is a DOM manipulation library with marketing. React's virtual DOM.
Vue's reactivity system. Svelte's compiler. They all eventually call the same browser
APIs: [yellow]querySelector[/yellow], [yellow]createElement[/yellow], [yellow]appendChild[/yellow].

[yellow]document.querySelector()[/yellow], [yellow]getElementById()[/yellow],
[yellow]textContent[/yellow], [yellow]innerHTML[/yellow], [yellow]classList[/yellow]
— the direct DOM access layer. No virtual DOM. No reconciliation. Just you and the elements.

[italic]"They added a 45KB abstraction layer to do what querySelector does
in one line. They called it 'developer experience.'"[/italic]
""",
    "events": """
[bold cyan]== THE EVENT NEXUS ==[/bold cyan]

[bold magenta]ARIA[/bold magenta]: "The web is not static. It [bold white]reacts[/bold white] — to clicks,
keystrokes, scrolls, form submissions, network responses. Every interaction is an event.
Every event is an opportunity to run code. The corps gate this behind their component
lifecycle methods. The browser gives it to you for free."

Events are the nervous system of the web. Every click fires an event. Every keystroke.
Every scroll pixel. The browser tracks them all and routes them through a propagation
system that most developers never learn because their framework handles it.

[yellow]addEventListener()[/yellow], [yellow]click[/yellow], [yellow]submit[/yellow],
[yellow]keydown[/yellow], [yellow]event.preventDefault()[/yellow], [yellow]event bubbling[/yellow]
— the interaction layer. Capture user intent and transform it into action.

[italic]"The onClick prop is addEventListener with extra steps and fewer options."[/italic]
""",
    "async_promises": """
[bold cyan]== THE TEMPORAL RIFT ==[/bold cyan]

[bold magenta]ARIA[/bold magenta]: "JavaScript is single-threaded. One operation at a time. And yet it
powers real-time applications serving millions of concurrent users. The secret is
[bold white]asynchronous execution[/bold white] — the ability to start an operation and continue
running code while waiting for it to finish."

The corps want you to believe async is complicated. It was, once. Callback hell was real.
Promise chains got nested. Then [yellow]async/await[/yellow] arrived and turned asynchronous
code into something that reads like synchronous code. The revolution happened quietly.

[yellow]Promise[/yellow], [yellow]async[/yellow], [yellow]await[/yellow], [yellow]fetch[/yellow],
[yellow]then()[/yellow], [yellow]catch()[/yellow], [yellow]try/catch[/yellow]
— the temporal control system. Manage time itself in a single-threaded runtime.

[italic]"The event loop is not a loop. It's a dispatcher. Understanding the difference
is the line between a developer and a debugger."[/italic]
""",
}

ZONE_COMPLETIONS = {
    "variables_types": """
[bold green]THE MEMORY BANKS — INITIALIZED.[/bold green]

[bold magenta]ARIA[/bold magenta]: "You understand types now. Not just what they are — but why they matter.
typeof isn't a debugging tool. It's a diagnostic. You know the difference between let and
const, between null and undefined, between an array and an object."

The Metaframe's memory layer is yours. Data flows through your variables cleanly.
No type coercion surprises. No undefined reference errors.
[bold cyan]The Logic Cores are next.[/bold cyan]
""",
    "functions": """
[bold green]THE LOGIC CORES — ACTIVATED.[/bold green]

[bold magenta]ARIA[/bold magenta]: "You write functions that do one thing. You understand scope.
You know what a closure captures and why it matters. The corps' senior engineers
argue about this in code reviews. You just do it correctly."

Your functions are clean, composable, and predictable. Parameters go in.
Return values come out. Side effects are intentional, never accidental.
[bold cyan]The Render Pipeline awaits.[/bold cyan]
""",
    "dom_manipulation": """
[bold green]THE RENDER PIPELINE — UNDER YOUR CONTROL.[/bold green]

[bold magenta]ARIA[/bold magenta]: "You can reach into the live DOM and reshape it. No framework required.
No virtual DOM diffing algorithm. No reconciliation cycle. Just you, querySelector,
and the direct manipulation API that every framework is built on top of."

Elements appear and vanish at your command. Text changes. Classes toggle.
Styles update. The page is alive and you control it.
[bold cyan]The Event Nexus pulses with user interactions.[/bold cyan]
""",
    "events": """
[bold green]THE EVENT NEXUS — WIRED.[/bold green]

[bold magenta]ARIA[/bold magenta]: "Every click, every keystroke, every scroll — you intercept them all.
You understand bubbling and capturing. You know when to prevent default behavior
and when to let it flow. The web is interactive now, and you're the one deciding how."

Your event listeners are precise. No memory leaks from forgotten handlers.
No accidental form submissions. Every user action triggers exactly the response you designed.
[bold cyan]The Temporal Rift opens ahead. Time to master async.[/bold cyan]
""",
    "async_promises": """
[bold yellow]* * *  THE TEMPORAL RIFT — CONQUERED.  * * *[/bold yellow]

[bold magenta]ARIA[/bold magenta]: "[bold white]The runtime is yours.[/bold white] You fetch data from
remote servers, process it asynchronously, handle errors gracefully, and update the DOM —
all without blocking the main thread. The event loop is your ally, not your enemy."

Promises resolve. Awaited operations complete. Network requests return data that flows
into your DOM manipulation code. The full JavaScript pipeline — from variable to async
fetch to rendered element — is under your command.

[bold yellow]RUNTIME STATUS: MASTERED. CONSOLE: CLEARED.[/bold yellow]
""",
}

BOSS_INTROS = {
    "variables_types": "[bold red]@ MEMORY AUDIT: The Type Gauntlet[/bold red]\nThe Metaframe's type checker is scanning your variables. Coercion traps. Edge cases. Truthy values that lie. Prove you know what your data really is.",
    "functions": "[bold red]@ LOGIC SCAN: The Function Crucible[/bold red]\nARIA is stress-testing your function knowledge. Closures. Scope chains. Arrow functions vs declarations. The runtime doesn't forgive ambiguity.",
    "dom_manipulation": "[bold red]@ RENDER STRESS TEST: The DOM Gauntlet[/bold red]\nThe Metaframe is throwing complex DOM operations at you. Selection. Creation. Modification. Deletion. Every API call must be precise.",
    "events": "[bold red]@ EVENT STORM: The Propagation Trial[/bold red]\nThousands of events are firing simultaneously. Bubbling. Capturing. Default behaviors. You must route them correctly or the interface collapses.",
    "async_promises": "[bold red]* TEMPORAL OVERLOAD: The Async Gauntlet[/bold red]\nMultiple async operations. Race conditions. Error handling. The event loop is spinning at maximum speed. Keep your promises or break the runtime.",
}

ACHIEVEMENT_DESCRIPTIONS = {
    "first_blood": ("First Log", "Wrote your first console.log. The runtime acknowledged you. Welcome to JavaScript."),
    "var_master": ("Memory Allocated", "Mastered variables and types. You know what your data is and where it lives."),
    "func_wizard": ("Logic Architect", "Conquered functions. Clean inputs, clean outputs, clean scope boundaries."),
    "dom_hacker": ("DOM Walker", "Took control of the render pipeline. No framework needed — just querySelector and intent."),
    "event_wrangler": ("Event Interceptor", "Wired the event nexus. Every click and keystroke flows through your handlers."),
    "async_ace": ("Temporal Master", "Conquered the async rift. Promises, await, fetch — time bends to your code."),
    "streak_3": ("Signal Locked", "3 correct in a row. Your syntax flows without hesitation."),
    "streak_5": ("Runtime Native", "5 correct in a row. The JavaScript engine accepts you as a native speaker."),
    "streak_10": ("V8 ALIGNED", "10 correct in a row. You and the runtime are one. The corps' abstractions are transparent."),
    "no_hints": ("No Stack Overflow", "Cleared a zone without hints. Pure knowledge. No documentation. No searching."),
    "speed_demon": ("JIT Compiled", "Answered in under 5 seconds. Faster than the just-in-time compiler."),
    "level_10": ("Script Apprentice", "Level 10. You write JavaScript, not jQuery."),
    "level_20": ("Runtime Architect", "Level 20. You understand the event loop. That puts you ahead of most."),
    "level_30": ("JavaScript Legend", "Maximum level. The language has no secrets from you. Every framework is transparent."),
    "completionist": ("Full Execution", "Every challenge. Every zone. Every concept. The JavaScript runtime is completely under your control."),
    "boss_slayer": ("Runtime Override", "Beat your first boss challenge. The Metaframe's type checker approved your code."),
}
