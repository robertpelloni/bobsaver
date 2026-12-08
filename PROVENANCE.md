# bobsaver_fix workdir snapshot — archive ref

**Ref:** `archive/bobsaver_fix-workdir-2026-12-07` on github.com/robertpelloni/bobsaver
**Created:** 2026-12-07 (absorption intake; ruling: duplicates -> archive refs, never delete)

**Why a root-commit snapshot:** the bobsaver_fix clone's git object store is comprehensively
corrupted (37,735 missing/invalid pointers per fsck — even HEAD's own tree is unreadable; third
member of this machine's corruption family after the HyperNexus missing blobs and the Windows
native-module damage). The workdir content is intact; this snapshot preserves it whole as a
root commit so it lives off-machine.

**Also preserved:** full copy incl. the damaged .git store at
`L:\_archive\bobsaver_fix-WORKDIR-PRESERVED-2026-12-07` (655M).

**Relationship to truth:** the truth copy is `workspace/bobsaver` (same origin remote). This
snapshot's 163-file workdir delta was recorded nowhere else. HEAD at time of capture: aa1ce35
(on origin/main). Heal note: missing blobs whose content exists in the workdir can be rewritten
via `git hash-object -w` (used successfully on `.pi/memory-blocks/agent.md` -> ed7e9603).
