# Design

{{generated_part}}

1. **Write docs/design.md:** architecture, data model, interfaces and errors. Give each milestone its own section with the same title as in the spec, and name the requirement IDs a section covers: `.agents/bin/spec` finds them that way. Required settings stay blank in example files, and the program refuses to start with a missing or example value.
2. **Open a decision issue** for each hard-to-reverse choice, the stack first, with context, options, decision and consequences. On owner acceptance label it accepted, add docs/decisions/ADR-NNN-name.md in a PR and close the issue with the link.
3. **Then set up the stack:** checks, services and CI steps in .agents/project.json, then run .agents/bin/project render.
   - Mark browser suites and other heavy checks exclusive.
   - Keep linters and formatters to the source folders, so they don't rewrite the method, skills or issue forms.
   - Add stack traps to the notes in {{slug}}-verify.
{{#ui}}4. **Build a clickable prototype** before planning any screen. Ask first which sites or apps the owner likes and why.
   - It has the main screen and one inner page, phone and desktop widths, every theme, movement and press feedback.
   - Get it approved in the client users will have, such as the chat app, mail client or phone. A web page only counts for a web page.
{{/ui}}
