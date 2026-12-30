# Four Lens Ideas

When a 100 mm part opens as 0.1 in a viewer, should you change the export settings, fix the importer, or leave the geometry alone? This skill helps you decide what to measure first.

This is a portable version of **Querdenken**, a German brainstorming skill. It looks at a problem from four perspectives, then keeps at most three ideas that lead to different, testable next steps. It works as a standalone Markdown instruction. It needs no API keys, helper scripts or external services.

## Try it

Copy this folder into your personal skills directory as `four-lens-ideas`, keeping `SKILL.md` at its root. In Claude Code the resulting file is `~/.claude/skills/four-lens-ideas/SKILL.md`. You can also use the text of [SKILL.md](SKILL.md) as instructions in a chat.

> /four-lens-ideas A 100 mm part measures 0.1 in my viewer. I already tried exporting it twice. How can I tell where the scale changed without modifying the original?

See the [worked example](EXAMPLE.md) for a short diagnostic plan. All measurements in the example are illustrative.

## Auf Deutsch

Der Skill nimmt vier Perspektiven ein. Wer arbeitet täglich damit? Was lässt sich aus einem anderen Fach übernehmen? Welche Annahme könnte falsch sein? Was lässt sich heute kostenlos testen?

> /four-lens-ideas Mein Bauteil ist 100 mm lang. Nach dem Import zeigt der Viewer 0,1 an. Wie prüfe ich, ob sich die Größe wirklich geändert hat? Die Originaldatei soll unverändert bleiben.

Du bekommst höchstens drei Vorschläge mit Beleg, möglichem Haken und einem konkreten Test. Der Skill empfiehlt, womit du anfangen solltest.
