<!-- Profile README for github.com/ZeroDay-Labz -->

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:FF5E5B,33:FFBC00,66:1D99F3,100:0d1117&height=240&section=header&text=ZERODAY-LABZ&fontSize=68&fontColor=ffffff&fontAlignY=35&animation=fadeIn&desc=linux%20first%20%C2%B7%20mostly%20rust%20%C2%B7%20open%20source&descSize=16&descAlignY=58&descColor=f3f4f6" width="100%" alt="ZeroDay-Labz" />

<div align="center">

<img src="assets/logo.png" width="180" alt="ZeroDay-Labz" />

<br/><br/>

<a href="https://ko-fi.com/zerodaylabs">
  <img alt="Support on Ko-fi" src="https://img.shields.io/badge/Support_the_Work-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white">
</a>
<a href="https://github.com/ZeroDay-Labz?tab=repositories&type=source">
  <img alt="17 public projects" src="https://img.shields.io/badge/17-public_projects-24292e?style=for-the-badge&logo=github&logoColor=white">
</a>
<img alt="Linux" src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black">
<img alt="Rust" src="https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white">

<br/><br/>

<a href="https://github.com/ZeroDay-Labz">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=22&pause=1600&color=FF5E5B&center=true&vCenter=true&width=720&lines=understand+how+things+actually+work;build+the+tools+they+should+have+shipped;ship+it+·+document+it+·+nothing+phones+home" alt="typing" />
</a>

</div>

<br/>

```sh
$ whoami
────────────────────────────────────────────────────────────────────
ZeroDay-Labz — an independent studio shipping Linux tools,
reverse-engineering work, and practical security research.

17 public repos · Rust first · PipeWire / Wayland / KDE native.
Nothing phones home. No telemetry, no accounts, no license servers.

$ ls ./flagships/
linkshot    voice-changer    Shrike    driftwave    OxideSip    Re-Code

$ ls ./research/
orbi960-research    tegra-fuzz    kryptos-k4

$ cat ./principles.txt
build to understand · test assumptions · reproduce or it didn't happen
document the find · ship it as a usable thing · nothing phones home
```

<br/>

## &nbsp;⚡&nbsp; Flagships

<table>

<tr>
<td width="50%" valign="top">

### 🖼️&nbsp;&nbsp;[linkshot](https://github.com/ZeroDay-Labz/linkshot)

Free open-source **Snagit alternative** for Linux and Windows. Scrolling capture, screen recorder (GIF/MP4 with mic, system audio, webcam), OCR text grab, vector editor. Wayland, X11, KDE native.

<img src="https://img.shields.io/github/v/release/ZeroDay-Labz/linkshot?include_prereleases&label=release&color=FF5E5B" alt="release"/> <img src="https://img.shields.io/github/last-commit/ZeroDay-Labz/linkshot?color=24292e&label=last%20commit" alt="last commit"/> <img src="https://img.shields.io/github/stars/ZeroDay-Labz/linkshot?color=FFBC00&label=%E2%98%85" alt="stars"/>

<details>
<summary>What's inside</summary>
<br>

Region / window / scrolling / long-page capture. Screen recorder with mic, system audio, cursor and webcam overlay, exporting to GIF or MP4. Built-in OCR text grab. Lightweight vector editor for annotating shots. Bundles `ffmpeg` and `tesseract` so it works on a clean install. Packaged as `.deb`, `.rpm`, Flatpak and a Windows single-file exe via GitHub Actions on each tag.

</details>

</td>
<td width="50%" valign="top">

### 🎙️&nbsp;&nbsp;[voice-changer](https://github.com/ZeroDay-Labz/voice-changer)

Realtime **voice changer for Linux**: natural pitch shifting, effects, presets, local AI voices. Ships as both a PipeWire virtual microphone and a CLAP plugin.

<img src="https://img.shields.io/github/v/release/ZeroDay-Labz/voice-changer?include_prereleases&label=release&color=FF5E5B" alt="release"/> <img src="https://img.shields.io/github/last-commit/ZeroDay-Labz/voice-changer?color=24292e&label=last%20commit" alt="last commit"/> <img src="https://img.shields.io/github/stars/ZeroDay-Labz/voice-changer?color=FFBC00&label=%E2%98%85" alt="stars"/>

<details>
<summary>What's inside</summary>
<br>

Mono 48 kHz pipeline, PipeWire virtual microphone on Linux and native in/out on Windows. CLAP plugin for DAW use (nice-plug), optional VST3. Local AI voices via ONNX Runtime (ROCm / CUDA / CPU) &mdash; nothing leaves the machine. D-Bus `org.voicechanger.Control` on Linux, named-pipe CLI on Windows. Self-test loads the engine against a tiny built-in model to verify GPU paths without recording voice.

</details>

</td>
</tr>

<tr>
<td width="50%" valign="top">

### 🧪&nbsp;&nbsp;[Shrike](https://github.com/ZeroDay-Labz/Shrike)

Clean-room **web security testing suite** in Rust. Intercepting HTTPS proxy, Repeater, Intruder, JWT tools, bundled Chromium. Addon system runs Burp BApps (Java + Python) next to native plugins.

<img src="https://img.shields.io/github/v/release/ZeroDay-Labz/Shrike?include_prereleases&label=release&color=FF5E5B" alt="release"/> <img src="https://img.shields.io/github/last-commit/ZeroDay-Labz/Shrike?color=24292e&label=last%20commit" alt="last commit"/> <img src="https://img.shields.io/github/stars/ZeroDay-Labz/Shrike?color=FFBC00&label=%E2%98%85" alt="stars"/>

<details>
<summary>What's inside</summary>
<br>

Full MITM HTTPS proxy with Repeater and Intruder. Content and hidden-parameter discovery, templated vulnerability scanner. JWT editor, out-of-band OAST interaction server. Bundled Chromium for authenticated crawls. Loads Burp BApp JARs and Jython BApps natively &mdash; your existing extensions keep working.

</details>

</td>
<td width="50%" valign="top">

### 🌊&nbsp;&nbsp;[driftwave](https://github.com/ZeroDay-Labz/driftwave)

Stream SoundCloud **in your terminal**. Genres, lyrics that follow the song, live visualizer, media keys. No account needed.

<img src="https://img.shields.io/github/v/release/ZeroDay-Labz/driftwave?include_prereleases&label=release&color=FF5E5B" alt="release"/> <img src="https://img.shields.io/github/last-commit/ZeroDay-Labz/driftwave?color=24292e&label=last%20commit" alt="last commit"/> <img src="https://img.shields.io/github/stars/ZeroDay-Labz/driftwave?color=FFBC00&label=%E2%98%85" alt="stars"/>

<details>
<summary>What's inside</summary>
<br>

Search by words, `#genre`, or paste a SoundCloud URL. LRCLIB-synced lyrics with per-track offset / anchor editing. Live spectrum visualizer in the TUI. Album art in terminals that support graphics (kitty, WezTerm, Konsole). Media-key integration via MPRIS. Shipped as `.deb`, `.rpm`, Flatpak.

</details>

</td>
</tr>

<tr>
<td width="50%" valign="top">

### ☎️&nbsp;&nbsp;[OxideSip](https://github.com/ZeroDay-Labz/OxideSip)

**SIP softphone** for Linux, built around how call workflows actually run &mdash; PipeWire-native routing, per-line taps, scriptable patchbay, Discord / mic / call all speaking the same graph.

<img src="https://img.shields.io/github/v/release/ZeroDay-Labz/OxideSip?include_prereleases&label=release&color=FF5E5B" alt="release"/> <img src="https://img.shields.io/github/last-commit/ZeroDay-Labz/OxideSip?color=24292e&label=last%20commit" alt="last commit"/> <img src="https://img.shields.io/github/stars/ZeroDay-Labz/OxideSip?color=FFBC00&label=%E2%98%85" alt="stars"/>

<details>
<summary>What's inside</summary>
<br>

iced UI, `rsipstack` under the hood, PipeWire for all audio. Multi-account / multi-line, per-line secondary stream that other apps (e.g. Discord) can mix into. Opt-in echo cancellation via PipeWire's module. STUN-based public address hinting. Blind transfer, hold, mute. Flatpak + native packages.

</details>

</td>
<td width="50%" valign="top">

### 🤖&nbsp;&nbsp;[Re-Code](https://github.com/ZeroDay-Labz/Re-Code)

Terminal-native **AI coding agent for your own machine**: local models first, approvals + sandbox, MCP, skills and plugins from the hubs you already know.

<img src="https://img.shields.io/github/v/release/ZeroDay-Labz/Re-Code?include_prereleases&label=release&color=FF5E5B" alt="release"/> <img src="https://img.shields.io/github/last-commit/ZeroDay-Labz/Re-Code?color=24292e&label=last%20commit" alt="last commit"/> <img src="https://img.shields.io/github/stars/ZeroDay-Labz/Re-Code?color=FFBC00&label=%E2%98%85" alt="stars"/>

<details>
<summary>What's inside</summary>
<br>

Full agent loop with per-tool approvals and a bubblewrap sandbox. Undo / rewind on sessions. MCP support (including stdio servers under bubblewrap). Imports OpenCode configs. Honest model facts &mdash; context, tools, vision and thinking are shown as *declared* until live-tested. Local Ollama is the default; cloud providers plug in behind an adapter.

</details>

</td>
</tr>

</table>

## &nbsp;🗺️&nbsp; The ecosystem

```mermaid
%%{init: {'theme':'base','themeVariables':{
  'primaryColor':'#0d1117',
  'primaryTextColor':'#e6edf3',
  'primaryBorderColor':'#FF5E5B',
  'lineColor':'#9ca3af',
  'clusterBkg':'#161b22',
  'clusterBorder':'#30363d',
  'fontFamily':'ui-sans-serif, system-ui, -apple-system, Segoe UI'
}}}%%
flowchart LR
  classDef audio fill:#1D99F3,stroke:#0ea5e9,color:#0d1117,font-weight:bold
  classDef dev   fill:#FFBC00,stroke:#eab308,color:#0d1117,font-weight:bold
  classDef sec   fill:#FF5E5B,stroke:#ef4444,color:#0d1117,font-weight:bold
  classDef sci   fill:#a855f7,stroke:#9333ea,color:#0d1117,font-weight:bold

  subgraph AUDIO["🎧 Linux audio stack"]
    VC[voice-changer]:::audio
    OS[OxideSip]:::audio
    DW[driftwave]:::audio
    US[ultimate-soundboard]:::audio
    FM[ferromix2]:::audio
    DP[discord-piper-fedora]:::audio
  end
  subgraph DEV["🛠️ Developer tools"]
    LS[linkshot]:::dev
    RC[Re-Code]:::dev
  end
  subgraph SEC["🔐 Security research"]
    SH[Shrike]:::sec
    OB[orbi960-research]:::sec
    TF[tegra-fuzz]:::sec
    ZE[ZDL-Echo]:::sec
    KK[kryptos-k4]:::sec
  end
  subgraph SCI["🔬 Experimental"]
    SG[shadowgrav]:::sci
  end

  VC-.-OS
  OS-.-DW
  OS-.-DP
  FM-.-VC
  LS===RC
  SH-.-OB
  SH-.-TF
```

## &nbsp;📡&nbsp; Research

- **[orbi960-research](https://github.com/ZeroDay-Labz/orbi960-research)** &mdash; Evidence-graded NETGEAR Orbi RBRE960 / RBSE960 (Qualcomm IPQ807x) owner-authorized root access and firmware analysis
- **[tegra-fuzz](https://github.com/ZeroDay-Labz/tegra-fuzz)** &mdash; Tegra X1 / Nintendo Switch RCM USB fuzzer, WiFi/HTTP exploit development
- **[kryptos-k4](https://github.com/ZeroDay-Labz/kryptos-k4)** &mdash; Approaches to the Kryptos K4 cipher

## &nbsp;📦&nbsp; Also around here

- **[ultimate-soundboard](https://github.com/ZeroDay-Labz/ultimate-soundboard)** &mdash; drag-and-drop soundboard that rips sounds out of legacy Flash `.swf` boards (the file is never run)
- **[ZDL-Echo](https://github.com/ZeroDay-Labz/ZDL-Echo)** &mdash; DTMF, MF (R1) and SF telecom signaling toolkit
- **[shadowgrav](https://github.com/ZeroDay-Labz/shadowgrav)** &mdash; parallelized O(n&sup2;) N-body gravity sim comparing Newton / MOND / NFW and fictional dark-matter models
- **[discord-piper-fedora](https://github.com/ZeroDay-Labz/discord-piper-fedora)** &mdash; wire Discord TTS to Piper neural TTS via Speech Dispatcher
- **[ferromix2](https://github.com/ZeroDay-Labz/ferromix2)** &mdash; virtual mixer for PipeWire / WirePlumber

## &nbsp;📓&nbsp; Lab notes
<!--START_SECTION:activity-->
<!-- Auto-populated by the Recent-activity workflow once it runs. -->
<!--END_SECTION:activity-->

## &nbsp;📊&nbsp; Live stats

<p align="center">
  <img height="165" alt="GitHub stats" src="https://github-readme-stats.vercel.app/api?username=ZeroDay-Labz&show_icons=true&hide=issues&theme=github_dark&bg_color=0d1117&title_color=FF5E5B&icon_color=FFBC00&text_color=e6edf3&border_color=1f2937&count_private=false&hide_rank=true"/>
  <img height="165" alt="Top languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=ZeroDay-Labz&layout=compact&langs_count=8&theme=github_dark&bg_color=0d1117&title_color=FF5E5B&text_color=e6edf3&border_color=1f2937"/>
</p>

<p align="center">
  <img height="165" alt="Streak" src="https://streak-stats.demolab.com?user=ZeroDay-Labz&theme=github-dark-blue&background=0D1117&border=1f2937&stroke=FF5E5B&ring=FF5E5B&fire=FFBC00&currStreakLabel=FF5E5B&sideLabels=e6edf3&dates=9ca3af"/>
</p>

<p align="center">
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/ZeroDay-Labz/ZeroDay-Labz/output/snake-dark.svg"/>
</p>

## &nbsp;🧱&nbsp; Stack

<p>
<img alt="Rust" src="https://img.shields.io/badge/-Rust-000000?style=flat&logo=rust&logoColor=white"/>
<img alt="Python" src="https://img.shields.io/badge/-Python-3776AB?style=flat&logo=python&logoColor=white"/>
<img alt="C" src="https://img.shields.io/badge/-C-A8B9CC?style=flat&logo=c&logoColor=black"/>
<img alt="Linux" src="https://img.shields.io/badge/-Linux-FCC624?style=flat&logo=linux&logoColor=black"/>
<img alt="Fedora" src="https://img.shields.io/badge/-Fedora-294172?style=flat&logo=fedora&logoColor=white"/>
<img alt="KDE Plasma" src="https://img.shields.io/badge/-KDE_Plasma-1D99F3?style=flat&logo=kde&logoColor=white"/>
<img alt="Wayland" src="https://img.shields.io/badge/-Wayland-FFBC00?style=flat&logo=wayland&logoColor=black"/>
<img alt="PipeWire" src="https://img.shields.io/badge/-PipeWire-15A2EC?style=flat&logo=pipewire&logoColor=white"/>
<img alt="iced" src="https://img.shields.io/badge/-iced-5E81AC?style=flat"/>
<img alt="egui" src="https://img.shields.io/badge/-egui-00B8D4?style=flat"/>
<img alt="Ghidra" src="https://img.shields.io/badge/-Ghidra-FF5E5B?style=flat"/>
<img alt="GDB" src="https://img.shields.io/badge/-GDB-A42E2B?style=flat"/>
</p>

---

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,33:1D99F3,66:FFBC00,100:FF5E5B&height=140&section=footer&text=support%20the%20research&fontSize=22&fontColor=ffffff&fontAlignY=70&animation=fadeIn" width="100%" alt="Support the work" />

<div align="center">

If one of these projects saved you time or you'd like to see the next one land, a one-time or monthly tip on Ko-fi goes directly into hardware, infrastructure, and the hours to ship it.

<br/>

<a href="https://ko-fi.com/zerodaylabs">
  <img alt="Support on Ko-fi" src="https://img.shields.io/badge/Donate_on-Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white">
</a>

</div>
