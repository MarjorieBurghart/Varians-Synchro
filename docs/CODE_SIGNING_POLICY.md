# Code signing policy

Free code signing provided by SignPath.io, certificate by SignPath Foundation.

**Status:** Varians-Synchro is applying to SignPath Foundation. Until the project is accepted, the ready-to-use versions are not signed.

## What is signed

The Windows program (`Varians-Synchro.exe`) of each ready-to-use version published on the [releases page](https://github.com/MarjorieBurghart/Varians-Synchro/releases). It is built by GitHub Actions ([`.github/workflows/binaries.yml`](../.github/workflows/binaries.yml)) from the tagged source code of this repository. The libraries of other open source projects included in the archive (Python, Qt, PySide6…) are not signed by this project. The macOS and Linux versions are not signed.

## Team roles

- Committers and reviewers: Marjorie Burghart (@MarjorieBurghart)
- Approvers: Marjorie Burghart (@MarjorieBurghart)

## How changes are made

Varians-Synchro is developed by Marjorie Burghart with the help of AI coding assistants. The GitHub account @PhiJaiC is operated by an AI coding assistant: it is not a team member and holds none of the roles above. It proposes every change as a pull request from a working branch; Marjorie Burghart reviews and merges each one. Only she publishes releases, and the Windows program of a release is signed only after she approves the signing request in SignPath.

## Privacy policy

This program will not transfer any information to other networked systems unless specifically requested by the user or the person installing or operating it. Varians-Synchro connects to the network only to read the IIIF manifests and images whose addresses the user enters; those servers are chosen by the user.
