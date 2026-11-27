# Shot Kinds & Visual Blocks Reference (`shots.py` + `hyperframes-registry`)

This cheatsheet lists every built-in shot kind in **YTB-Edit-Kit** (`tools/edit_kit/KINDS.md`) plus how to combine them with the **450+ blocks in HyperFrames Registry**.

---

## 1. YTB-Edit-Kit Built-In Shot Kinds (`videos/<name>/shots.py`)

Every shot in `SHOTS = [...]` is a Python `dict(...)` with:
- `at`: exact starting phrase from `audio/words_tight.json`
- `kind`: one of the 23 shot kinds below
- `sfx` (optional): `"whoosh"`, `"pop"`, `"click"`, `"ding"`, `"typing"`, `"error"`, `"hit"`, `"boom"`, or `"scratch"` (reads from `sfx/<name>.wav` or `.mp3` with a 0.35s minimum separation).

### Category A: Text & Punch
| Kind | What It Shows | Code Example |
|---|---|---|
| `words` | Giant kinetic words rising on your voice (`gold={...}` highlights words in your brand accent color) | `dict(at="here are 10 tools", kind="words", lines=[["10", "TOOLS"]], gold={"10"}, size=230)` |
| `chips` | Pill labels popping in on specific spoken words (`"gold"`, `"red"`, `"green"`) | `dict(at="no hype, no setup", kind="chips", items=[("no hype", "gold", "hype"), ("no setup", "gold", "setup")])` |
| `strike2` | Crosses out the old misconception on `strike_at` and raises the new truth on `new_at` | `dict(at="isn't how fast", kind="strike2", old="how fast they type", new="which tools they know", strike_at="type", new_at="tools")` |
| `chapter` | Numbered section / chapter title card | `dict(at="step one", kind="chapter", no="01", name="PLAN", sub="before any code")` |

### Category B: Compare & Measure
| Kind | What It Shows | Code Example |
|---|---|---|
| `pick2` | Side-by-side Versus cards appearing on their respective cue words | `dict(at="so use", kind="pick2", left=("BEGINNER", "types fast", "beginner"), right=("EXPERIENCED", "knows tools", "experienced"))` |
| `bars2` | Two horizontal/vertical bars comparing real numbers; second bar grows on `b_at` | `dict(at="one prompt costs", kind="bars2", title="tokens", a=("one skill", 1), b=("ten pasted prompts", 9), b_at="prompts")` |
| `gauge` | Speedometer-style needle swinging into your accent zone on `at_word` | `dict(at="what moves the needle", kind="gauge", label="moves the needle", accent_word="needle", at_word="needle")` |
| `meter` | Row of capacity blocks that vanish (`mode="vanish"`) or fill (`mode="fill"`) | `dict(at="my tokens vanished", kind="meter", mode="vanish", label="my tokens")` |
| `tries` | 5 attempts failing with red Xs one by one until the 5th succeeds on `ok_at` | `dict(at="so I kept testing", kind="tries", ok_at="worked", win_label="clean loop", win_at="worked")` |

### Category C: Diagrams & Maps
| Kind | What It Shows | Code Example |
|---|---|---|
| `flow` | Step-by-step icon flow connected by arrows (`folder`, `file`, `terminal`, `browser`, `map`, `github`, `cube`, `image`, `check`, `lock`, `eye`, `claude`) | `dict(at="a skill is a folder", kind="flow", items=[("folder", "a small folder", "folder"), ("file", "instructions", "instructions"), ("check", "used when needed", "needed")])` |
| `nodes` | Central concept with radial nodes & connecting lines drawing on spoken words (`(label, x, y, word)`) | `dict(at="three things matter", kind="nodes", items=[("how it works", 960, 190, "works"), ("the limits", 1480, 830, "limits"), ("why it costs", 440, 830, "costs")])` |
| `hub` | Full blurred map of all items in `REPOS` with current item highlighted | `dict(at="here are the tools", kind="hub", mode="intro")` |
| `card` | Focused topic card for item index `n` from `REPOS` | `dict(at="the first one is", kind="card", n=0)` |

### Category D: Screens, B-Roll & Footage
| Kind | What It Shows | Code Example |
|---|---|---|
| `screen` | Framed app/website recording or screenshot (`still=True`) with optional animated highlight box `mark=(x, y, w, h)` on `mark_at` (1728×884 inner canvas) | `dict(at="so I opened", kind="screen", src="screens/site.mp4", label="site.com", mstart=2.0, mark=(120, 300, 500, 80), mark_at="pricing")` |
| `full` | Clean full-screen 1920×1080 b-roll (automatically suppresses captions/stamps so b-roll stays clean) | `dict(at="every morning", kind="full", src="broll/desk.mp4", mstart=1.5)` |
| `split` | Side-by-side Before & After video/image comparison | `dict(at="your app instantly", kind="split", fit=True, left=dict(src="rec/before.mp4", tag="before"), right=dict(src="rec/after.mp4", tag="after"))` |
| `gif` | Framed reaction GIF/meme (converted via `tools/gif2mp4.py` and listed in `GIFS`) | `dict(at="waste an hour", kind="gif", g="react", cap="waste an hour", gold={"hour"})` |
| `film` | Rapid sequence of clips playing one after another | `dict(at="here is what it made", kind="film", items=[...])` |
| `rec` | Placeholder card telling you what screen recording you still need to capture | `dict(at="watch this", kind="rec", no="03", label="the login test", what="record: click login, show the error")` |

### Category E: Re-Created Real Apps
| Kind | What It Shows | Code Example |
|---|---|---|
| `chat` | Re-created AI chat window (`you`, `claude`, `tool`, `out`, `err`, `ok`) synced to spoken words | `dict(at="I asked it", kind="chat", title="habit-tracker", lines=[("you", "Build a habit tracker", None), ("claude", "Here is the plan...", "plan")])` |
| `term` | Re-created terminal (`cmd`, `out`, `err`, `ok`, `rl`) typing commands on cue | `dict(at="run one line", kind="term", title="Terminal", lines=[("cmd", "npm run build", None), ("err", "Error: module not found", "error")])` |
| `file` | Code/markdown editor window highlighting line numbers `(line_idx, cue_word)` from `FILES` | `dict(at="the plan says", kind="file", file="plan", marks=[(1, "login")])` |
| `prompts` | Animated stack of `n` saved prompt cards | `dict(at="I saved a ton of prompts", kind="prompts", label="saved prompt", n=22)` |
| `sketch` | Grey wireframe app mockup (`landing`, `form`, `wall`, `prompt`, `spec`, `code`, `reader`) with overlay chips | `dict(at="the results were bad", kind="sketch", ui="landing", chips=[("the results were bad", "red", "bad")])` |
| `ytwall` | Wall of YouTube thumbnails, titles, channels, and view counts | `dict(at="everyone is posting", kind="ytwall", set="hype")` |

---

## 2. HyperFrames Registry (450+ Custom Blocks & Components)

When you want custom motion graphics beyond the 24 standard YouTube shot kinds (e.g. 3D camera moves, animated bar-chart races, globe maps, WebGL shader transitions, kinetic 3D typography), use the `/hyperframes-registry` skill:

```bash
npx hyperframes catalog                  # Browse all 450+ blocks and components
npx hyperframes catalog --search chart   # Search for chart blocks
npx hyperframes add <block-name>         # Install editable HTML/GSAP source into your composition
```
