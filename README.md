<p align="center">
  <img src="assets/radiant-blaze-header.svg" alt="Radiant Blaze header: Talha Ahmed, cybersecurity, DFIR, and privacy-first software" width="100%">
</p>

# Radiant Blaze

**Talha Ahmed** · BS Cybersecurity student · Security engineering, DFIR & privacy-first software

I build practical tools for security analysis, privacy-conscious Android software, and content-driven web systems. My work focuses on making technical problems easier to inspect, verify, and explain.

[Portfolio](https://radiant-blaze.github.io/) · [Blog](https://radiant-blaze.github.io/pages/blog.html) · [CTF Writeups](https://radiant-blaze.github.io/pages/ctf.html) · [LinkedIn](https://www.linkedin.com/in/talha-ahmed-0942b927b/)

---

## About Me

I'm Talha Ahmed, a BS Cybersecurity student at DHA Suffa University and the person behind **Radiant Blaze**. My interests sit at the intersection of cybersecurity, software development, privacy, and practical engineering.

I like building tools that make security work more understandable: offline DFIR analysis, local-first Android diagnostics, and static web systems for sharing notes and CTF writeups. I learn by reading, building, testing, and documenting what I find, with a particular interest in Windows evidence, privacy-focused software, and web security.

I'm open to collaborating on security tooling, privacy-focused software, and web projects where I can learn and contribute.

---

## Dashboard

### GitHub Intelligence

![Radiant Blaze GitHub statistics: public commits, stars, pull requests, and issues](assets/dashboard/github-stats.svg)

### Programming Languages

![Radiant Blaze top programming languages by public repository code distribution](assets/dashboard/top-languages.svg)

Language percentages reflect public repository code distribution, not proficiency.

### Contribution Activity

![Radiant Blaze GitHub contribution activity graph](assets/dashboard/activity-graph.svg)

### Coding Analytics

![Radiant Blaze WakaTime coding analytics card](assets/dashboard/wakatime.svg)

![Radiant Blaze contribution streak: current streak, longest streak, and total contributions](assets/dashboard/streak.svg)

### Latest Writing and CTF Research

<!-- WRITING-LIST:START -->
- [Making a Static Astro Site Feel Like an App](https://radiant-blaze.github.io/generated/posts/web-development/022-static-site-app-feel.html) · `2026-11-27`
- [Building a Searchable Topic Layer](https://radiant-blaze.github.io/generated/posts/web-development/023-searchable-topic-layer.html) · `2026-11-20`
- [hoe-ap · Digital Pakistan Red Team CTF](https://radiant-blaze.github.io/generated/writeups/Digital-Pakistan-Red-Team-CTF/hoe-ap.html) · `2026-11-14`
- [Helios Vault · Digital Pakistan Red Team CTF](https://radiant-blaze.github.io/generated/writeups/Digital-Pakistan-Red-Team-CTF/helios-vault.html) · `2026-11-14`
<!-- WRITING-LIST:END -->

### Achievements

![Radiant Blaze public activity milestones](assets/dashboard/trophies.svg)

### Contribution Snake

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Radiant-Blaze/Radiant-Blaze/output/github-contribution-grid-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Radiant-Blaze/Radiant-Blaze/output/github-contribution-grid-snake.svg">
  <img src="https://raw.githubusercontent.com/Radiant-Blaze/Radiant-Blaze/output/github-contribution-grid-snake.svg" alt="Radiant Blaze GitHub contribution snake animation" width="100%">
</picture>

---

## Featured Projects

### [Lacuna](https://github.com/Radiant-Blaze/Lacuna)

**Offline evidence-trust analysis for Windows DFIR bundles**

Lacuna verifies evidence bundles, separates trust states from coverage states, evaluates whether expected telemetry exists across an investigation window, and produces evidence-linked findings in JSON, Markdown, and HTML. It includes a read-only PowerShell collector and runs offline; it does not claim to decide whether a host is compromised or clean.

`Python` · `PowerShell` · `Jinja2` · `PyYAML` · `PyInstaller`

**Status:** Release candidate `1.0.0`, not yet publicly released. Windows 10 and non-English Windows UI compatibility have not been validated.

[Repository](https://github.com/Radiant-Blaze/Lacuna) · [Documentation](https://github.com/Radiant-Blaze/Lacuna/blob/main/project/docs/handbook.md)

---

### [Private Fix App](https://github.com/Radiant-Blaze/private-fix-app)

**Local-only Android diagnostics and maintenance**

Private Fix App combines review-first storage cleanup, battery and thermal diagnostics, read-only system audits, privacy checks, and local reports in one Android app. It declares no `INTERNET` permission and has no accounts, ads, analytics, tracking, or remote servers; deletions require explicit review.

`Kotlin` · `Jetpack Compose` · `Material 3` · `Room` · `SQLCipher` · `DataStore` · `WorkManager` · `Paging 3`

[Repository](https://github.com/Radiant-Blaze/private-fix-app) · [Project README](https://github.com/Radiant-Blaze/private-fix-app#readme)

---

### [Radiant Blaze Website](https://github.com/Radiant-Blaze/radiant-blaze.github.io)

**Cybersecurity portfolio, blog, and CTF writeup archive**

A static Astro site that turns Markdown and JSON content into a portfolio, blog, searchable CTF writeup archive, RSS and JSON feeds, topic hubs, and generated social cards. It is built for GitHub Pages and documents my software notes, Linux workflows, and CTF work.

<p align="center">
  <img src="assets/radiant-blaze-website-homepage.png" alt="Radiant Blaze website homepage showing the retro-styled hero and latest content cards" width="100%">
</p>

`Astro` · `TypeScript` · `JavaScript` · `CSS` · `Markdown` · `Node.js` · `sharp` · `GitHub Actions`

[Live site](https://radiant-blaze.github.io/) · [Repository](https://github.com/Radiant-Blaze/radiant-blaze.github.io) · [Portfolio](https://radiant-blaze.github.io/portfolio/)

---

## Technical Arsenal

| Area | Technologies and practices |
| --- | --- |
| **Programming Languages** | `Python` `Kotlin` `Java` `C` `C++` `JavaScript` `TypeScript` `PowerShell` `Lua` |
| **Frameworks and Development** | `Astro` `Jetpack Compose` `Material 3` `Room` `DataStore` `WorkManager` `Paging 3` `Jinja2` `Node.js` `Gradle` |
| **Cybersecurity and DFIR** | `Windows event log analysis` `Evidence integrity` `Read-only collection` `Evidence-trust analysis` `Privacy engineering` `CTF analysis` |
| **Operating Systems and Environments** | `Windows` `Linux` `Android` `GitHub Pages` |
| **Tools and Infrastructure** | `Git` `GitHub Actions` `uv` `PyInstaller` `pytest` `Ruff` `mypy` `Android Studio` `Rainmeter` |

---

## Areas of Interest

- **Digital Forensics and Incident Response** — evidence trust, Windows telemetry, and investigation-window coverage.
- **Security Engineering** — read-only collection, defensive tooling, and evidence-linked reporting.
- **Web Application Security** — validation boundaries, static-site architecture, and secure defaults.
- **Privacy Engineering** — local-only Android diagnostics, minimal permissions, and on-device data handling.
- **Security Automation** — deterministic analysis, build checks, and CI workflows.
- **CTFs and Technical Research** — cryptography, pwn, web challenges, and written analysis.

---

## Currently Exploring

- **DFIR analysis:** evidence-trust modeling, coverage states, and Windows telemetry in Lacuna.
- **Privacy-first Android engineering:** local diagnostics, encrypted history, and minimal permissions in Private Fix App.
- **Static web engineering:** Astro content pipelines, search, feeds, and accessible interfaces in the Radiant Blaze website.
- **CTF practice:** cryptography, pwn, and web challenges documented in the CTF archive.

---

## Writing and Knowledge Sharing

Field notes, project writeups, and CTF solutions live on [Radiant Blaze](https://radiant-blaze.github.io/).

- [Portfolio](https://radiant-blaze.github.io/portfolio/) — selected projects and technical focus.
- [Blog](https://radiant-blaze.github.io/pages/blog.html) — Linux, web development, and build notes.
- [CTF Writeups](https://radiant-blaze.github.io/pages/ctf.html) — cryptography, pwn, and web challenge writeups.
- [Recent Updates](https://radiant-blaze.github.io/pages/feed.html) — latest posts and writeups.
- [RSS feed](https://radiant-blaze.github.io/rss.xml) · [JSON feed](https://radiant-blaze.github.io/feed.json)

---

## Connect

- **GitHub:** [github.com/Radiant-Blaze](https://github.com/Radiant-Blaze)
- **Portfolio:** [radiant-blaze.github.io](https://radiant-blaze.github.io/)
- **LinkedIn:** [Talha Ahmed](https://www.linkedin.com/in/talha-ahmed-0942b927b/)

---

<p align="center">
  <sub>Radiant Blaze · Talha Ahmed · Cybersecurity, DFIR & privacy-first software</sub>
</p>
