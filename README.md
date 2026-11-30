# Scapy Web UI

[![build](https://github.com/WhatIsHeDoing/ScapyWebUI/actions/workflows/build.yml/badge.svg)](https://github.com/WhatIsHeDoing/ScapyWebUI/actions/workflows/build.yml)
[![Dependabot auto-approve](https://github.com/WhatIsHeDoing/ScapyWebUI/actions/workflows/dependabot-approve.yml/badge.svg)](https://github.com/WhatIsHeDoing/ScapyWebUI/actions/workflows/dependabot-approve.yml)

![Example](demo/example.png)

## 👋 Introduction

This repository demonstrates a simple web interface calling a [Flask] API to invoke network inspection calls using the [Scapy] framework.

## 💾 Setup

Scapy has a _lot_ of optional dependencies! Those for Linux can be installed using `just install_fedora` and `just install_ubuntu`.
The Node.js and Python dependencies can be installed using `just install`.

## 🚀 Run

Open a terminal and run [Just]. The `sudo` used in the command is often required due to file and network I/O.

## 🧪 Test

Run the integration test suite with `just test`, which `just ci` also runs.
This uses [Playwright] headless browser tests to verify the UI works as expected.
The suite serves the app itself on a free port and swaps Scapy's traceroute for a fake, so it needs neither a running app nor root.
You can see these in a browser using `just test_interactive`.
Screenshots of successful tests are stored in the [`screenshots`](/screenshots/) directory.

`just test_root` runs the one test of the real traceroute, under `sudo`, since Scapy opens raw sockets and looks up each hop's network over whois.

[Flask]: https://flask.palletsprojects.com/
[Just]: https://just.systems/
[Playwright]: https://playwright.dev/
[Scapy]: https://scapy.net/
